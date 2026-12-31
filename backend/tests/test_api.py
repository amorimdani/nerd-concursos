"""API integration tests for BACEN Auditor Prep."""

import os
import tempfile
import pytest
from fastapi.testclient import TestClient

_TMP_DB = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
_TMP_DB.close()
os.environ["DATABASE_URL"] = f"sqlite:///{_TMP_DB.name}"

from app.main import app  # noqa: E402


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def test_health(client: TestClient):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_subjects_and_playlist_toggle(client: TestClient):
    r = client.get("/api/subjects?cargo_focus=Auditor%20TI")
    assert r.status_code == 200
    subjects = r.json()
    assert len(subjects) >= 8

    first_slug = subjects[0]["slug"]
    detail = client.get(f"/api/subjects/{first_slug}")
    assert detail.status_code == 200
    body = detail.json()
    assert len(body["topics"]) >= 1
    assert len(body["resources"]) >= 1

    topic = body["topics"][0]
    assert len(topic["topic_links"]) >= 1
    assert all(lnk["url"].startswith("https://") for lnk in topic["topic_links"])
    for sub in topic["subtopics"]:
        assert sub in topic["subtopic_links"]
        assert len(topic["subtopic_links"][sub]) >= 1

    topic_id = topic["id"]
    t_resp = client.patch(f"/api/subjects/topics/{topic_id}/toggle")
    assert t_resp.status_code == 200
    assert t_resp.json()["completed"] is True
    assert len(t_resp.json()["topic_links"]) >= 1

    res_id = body["resources"][0]["id"]
    r_resp = client.patch(f"/api/subjects/resources/{res_id}/toggle")
    assert r_resp.status_code == 200
    assert r_resp.json()["completed"] is True


def test_questions_and_simulado_flow(client: TestClient):
    q_resp = client.get("/api/questions?banca=FGV")
    assert q_resp.status_code == 200
    questions = q_resp.json()
    assert len(questions) >= 5

    q0 = questions[0]
    ans = client.post(f"/api/questions/{q0['id']}/answer", json={"selected_key": q0["options"][0]["key"]})
    assert ans.status_code == 200
    assert "correct_key" in ans.json()
    assert "explanation" in ans.json()

    sim_create = client.post("/api/simulados", json={"title": "Teste FGV", "banca": "FGV", "count": 5})
    assert sim_create.status_code == 200
    sim = sim_create.json()
    assert len(sim["questions"]) == 5

    answers = {str(q["id"]): q["options"][0]["key"] for q in sim["questions"]}
    sim_sub = client.post(
        f"/api/simulados/{sim['id']}/submit",
        json={"answers": answers, "duration_seconds": 120},
    )
    assert sim_sub.status_code == 200
    res = sim_sub.json()
    assert res["total_questions"] == 5
    assert len(res["breakdown"]) >= 1
    assert len(res["review"]) == 5

    dash = client.get("/api/dashboard")
    assert dash.status_code == 200
    assert dash.json()["simulados_completed"] >= 1


def test_simulado_child_topic_and_commented_review(client: TestClient):
    subjects = client.get("/api/subjects").json()
    lp = next(s for s in subjects if s["slug"] == "lingua-portuguesa")
    assert len(lp["topics"]) >= 1
    first_topic = lp["topics"][0]

    sim_resp = client.post(
        "/api/simulados",
        json={
            "title": "Simulado LP Semântica",
            "banca": "FGV",
            "subject_id": lp["id"],
            "topic_id": first_topic["id"],
            "subtopic": "Semântica",
            "count": 5,
        },
    )
    assert sim_resp.status_code == 200
    sim = sim_resp.json()
    assert len(sim["questions"]) >= 1
    assert any("imaculada" in q["statement"].lower() or "semântic" in q["topic_tag"].lower() for q in sim["questions"])

    answers = {str(q["id"]): q["options"][0]["key"] for q in sim["questions"]}
    sub_resp = client.post(
        f"/api/simulados/{sim['id']}/submit",
        json={"answers": answers, "duration_seconds": 45},
    )
    assert sub_resp.status_code == 200
    review_item = sub_resp.json()["review"][0]
    assert len(review_item["options"]) >= 4
    assert len(review_item["explanation"]) > 20
    assert "fgv_tip" in review_item
    assert "is_real" in review_item
    assert any(q["is_real"] is True for q in sim["questions"])


def test_questions_pagination_and_real_filter(client: TestClient):
    paged = client.get("/api/questions/paged?page=1&page_size=10").json()
    assert paged["total"] >= 60
    assert len(paged["items"]) == 10
    assert paged["total_pages"] >= 6

    real_only = client.get("/api/questions/paged?is_real=true&page=1&page_size=50").json()
    assert real_only["total"] >= 20
    assert all(q["is_real"] is True for q in real_only["items"])

    sim_only = client.get("/api/questions/paged?is_real=false&page=1&page_size=50").json()
    assert sim_only["total"] >= 30
    assert all(q["is_real"] is False for q in sim_only["items"])


def test_questions_topic_subtopic_difficulty_filters(client: TestClient):
    subjects = client.get("/api/subjects").json()
    lp = next(s for s in subjects if s["slug"] == "lingua-portuguesa")
    first_topic = lp["topics"][0]

    filtered = client.get(
        f"/api/questions/paged?subject_id={lp['id']}&topic_id={first_topic['id']}&subtopic=Semântica&difficulty=Média"
    )
    assert filtered.status_code == 200
    assert filtered.json()["total"] >= 1

    empty_sub = client.get(
        f"/api/questions/paged?subject_id={lp['id']}&topic_id={first_topic['id']}&subtopic=SubtopicoInexistenteXYZ"
    )
    assert empty_sub.status_code == 200
    assert empty_sub.json()["total"] == 0

    sim_empty = client.post(
        "/api/simulados",
        json={
            "title": "Simulado Vazio",
            "banca": "FGV",
            "subject_id": lp["id"],
            "topic_id": first_topic["id"],
            "subtopic": "SubtopicoInexistenteXYZ",
            "count": 5,
        },
    )
    assert sim_empty.status_code == 400


def test_cebraspe_scoring_result_endpoint_and_error_notebook(client: TestClient):
    # Create a Cebraspe simulado with countdown timer
    sim_resp = client.post(
        "/api/simulados",
        json={
            "title": "Simulado Cebraspe Teste",
            "banca": "Todas",
            "exam_mode": "cebraspe",
            "time_limit_seconds": 600,
            "count": 4,
        },
    )
    assert sim_resp.status_code == 200
    sim = sim_resp.json()
    assert sim["exam_mode"] == "cebraspe"
    assert sim["time_limit_seconds"] == 600

    # Leave the last question blank and answer the first three
    partial_answers = {str(q["id"]): q["options"][0]["key"] for q in sim["questions"][:3]}
    sub_resp = client.post(
        f"/api/simulados/{sim['id']}/submit",
        json={"answers": partial_answers, "duration_seconds": 180},
    )
    assert sub_resp.status_code == 200
    result = sub_resp.json()
    assert result["exam_mode"] == "cebraspe"
    assert result["blank_count"] == 1
    assert result["correct_count"] + result["wrong_count"] == 3
    assert result["net_score"] == max(0, result["correct_count"] - result["wrong_count"])
    assert "Cebraspe" in result["pass_criteria"]

    # Retrieve historical result via GET endpoint
    hist_resp = client.get(f"/api/simulados/{sim['id']}/result")
    assert hist_resp.status_code == 200
    hist = hist_resp.json()
    assert hist["id"] == sim["id"]
    assert hist["blank_count"] == 1
    assert len(hist["review"]) == 4

    # Verify question status filters and dashboard wrong_question_count
    dash = client.get("/api/dashboard").json()
    assert "wrong_question_count" in dash

    unanswered = client.get("/api/questions/paged?status=unanswered&page=1&page_size=50")
    assert unanswered.status_code == 200

    search_resp = client.get("/api/questions/paged?search=Scrum&page=1&page_size=20")
    assert search_resp.status_code == 200

    # If there are wrong questions, test status=wrong and only_wrong simulado creation
    if dash["wrong_question_count"] > 0:
        wrong_list = client.get("/api/questions/paged?status=wrong&page=1&page_size=50").json()
        assert wrong_list["total"] == dash["wrong_question_count"]

        wrong_sim = client.post(
            "/api/simulados",
            json={
                "title": "Revisão Erros",
                "banca": "Todas",
                "only_wrong": True,
                "count": 5,
            },
        )
        assert wrong_sim.status_code == 200
        assert len(wrong_sim.json()["questions"]) >= 1

