"""Idempotent database seeder parsing bacen_sumario_por_temas.md and curated catalog."""

from pathlib import Path
import re
from sqlalchemy.orm import Session
from app.models import Subject, Topic, StudyResource, Question
from app.seed_data import SUBJECT_CATALOG, EXTRA_TOPICS_BY_SLUG, QUESTIONS_BANK


def _find_summary_file() -> Path | None:
    """Locate bacen_sumario_por_temas.md relative to backend or workspace root."""
    candidates = [
        Path(__file__).resolve().parents[2] / "bacen_sumario_por_temas.md",
        Path("/app/bacen_sumario_por_temas.md"),
        Path("bacen_sumario_por_temas.md"),
    ]
    for path in candidates:
        if path.exists():
            return path
    return None


def _clean_prefix(text: str) -> str:
    """Strip leading numbering like '1.2 ', '11 ', '5.1. ' from a topic/subtopic."""
    return re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", text.strip()).strip()


def _split_glued_items(text: str) -> list[str]:
    """Split glued numbered items ('A. 2. B. 3. C') or long multi-sentence blocks."""
    # First split on numbered markers like ". 2. " or " 5.1 "
    parts = re.split(r"(?<=[.;])\s+(?=\d+(?:\.\d+)*\.?\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ])", text.strip())
    expanded: list[str] = []
    for part in parts:
        cleaned = _clean_prefix(part)
        if not cleaned:
            continue
        # If still very long (> 120 chars) with multiple sentences, split by sentence boundary
        if len(cleaned) > 120 and ". " in cleaned:
            sentences = [s.strip().rstrip(".") + "." for s in re.split(r"\.\s+", cleaned) if s.strip()]
            expanded.extend(sentences)
        else:
            expanded.append(cleaned)
    return expanded


def _normalize_topic(raw_title: str, raw_subtopics: list[str]) -> tuple[str, list[str]]:
    """Produce a clean, readable title and deduplicated subtopics list."""
    title_parts = _split_glued_items(raw_title)
    title = title_parts[0] if title_parts else raw_title.strip()
    extra_from_title = title_parts[1:] if len(title_parts) > 1 else []

    merged_subs: list[str] = []
    for s in extra_from_title + raw_subtopics:
        s_clean = s.strip()
        if not s_clean or re.match(r"^Em\s+.+:$", s_clean):
            continue
        for piece in _split_glued_items(s_clean):
            if piece and piece.lower() != title.lower() and piece not in merged_subs:
                merged_subs.append(piece)

    # Fix dangling comma in title (e.g. "Princípios e práticas de DevOps," + subtopic)
    if title.endswith(",") and merged_subs:
        title = f"{title} {merged_subs.pop(0)}"

    return title[:380], merged_subs[:30]


def _parse_markdown_sections(md_path: Path) -> dict[str, list[dict]]:
    """Parse ## sections and numbered topics from bacen_sumario_por_temas.md."""
    sections: dict[str, list[dict]] = {}
    current_h2: str | None = None
    seen_topics: dict[str, dict[str, dict]] = {}
    current_topic: dict | None = None

    lines = md_path.read_text(encoding="utf-8").splitlines()
    for raw in lines:
        line = raw.rstrip()
        if line.startswith("## "):
            current_h2 = line.strip()
            sections.setdefault(current_h2, [])
            seen_topics.setdefault(current_h2, {})
            current_topic = None
            continue

        if not current_h2 or line.startswith("### ") or not line.strip():
            continue

        if line.startswith("*(Tópicos já listados"):
            continue

        m_top = re.match(r"^\d+\.\s+(.+)$", line)
        if m_top:
            title = _clean_prefix(m_top.group(1))
            key = title.lower()
            if title and key not in seen_topics[current_h2]:
                current_topic = {"title": title, "subtopics": [], "source_tag": "Edital BACEN"}
                seen_topics[current_h2][key] = current_topic
                sections[current_h2].append(current_topic)
            elif title:
                # Merge subtopics into existing topic instead of dropping them
                current_topic = seen_topics[current_h2][key]
            continue

        m_sub = re.match(r"^\s+[-*]\s+(.+)$", line)
        if m_sub and current_topic is not None:
            sub = m_sub.group(1).strip()
            if sub and sub not in current_topic["subtopics"]:
                current_topic["subtopics"].append(sub)

    # Normalize every parsed topic for readability
    for h2, items in sections.items():
        normalized = []
        for item in items:
            clean_title, clean_subs = _normalize_topic(item["title"], item["subtopics"])
            normalized.append({"title": clean_title, "subtopics": clean_subs, "source_tag": item["source_tag"]})
        sections[h2] = normalized

    return sections


def _build_topics_for_subject(item: dict, parsed_sections: dict[str, list[dict]]) -> list[dict]:
    """Collect ordered, deduplicated topics for a subject."""
    topics: list[dict] = []
    seen_titles: set[str] = set()
    for header in item.get("md_headers", []):
        for t in parsed_sections.get(header, []):
            key = t["title"].lower()
            if key in seen_titles:
                continue
            seen_titles.add(key)
            topics.append(t)

    for extra in EXTRA_TOPICS_BY_SLUG.get(item["slug"], []):
        key = extra["title"].lower()
        if key not in seen_titles:
            seen_titles.add(key)
            topics.append(extra)

    if not topics:
        topics.append(
            {
                "title": f"Fundamentos e Tópicos Principais de {item['name']}",
                "subtopics": [item["description"]],
                "source_tag": "Edital BACEN",
            }
        )
    return topics


def seed_database(db: Session) -> None:
    """Populate database if empty, or sync missing subjects/topics from SUBJECT_CATALOG."""
    md_path = _find_summary_file()
    parsed_sections = _parse_markdown_sections(md_path) if md_path else {}

    if db.query(Subject).count() > 0:
        existing_by_slug = {s.slug: s for s in db.query(Subject).all()}
        catalog_slugs = {item["slug"] for item in SUBJECT_CATALOG}

        # Remove obsolete grouped subject if present (no questions reference it)
        for slug, old_subj in list(existing_by_slug.items()):
            if slug not in catalog_slugs:
                db.delete(old_subj)
                del existing_by_slug[slug]

        # Ensure all 17 subjects exist and have up-to-date order/topics/resources
        for item in SUBJECT_CATALOG:
            subj = existing_by_slug.get(item["slug"])
            if subj is None:
                subj = Subject(
                    slug=item["slug"],
                    name=item["name"],
                    category=item["category"],
                    cargo_focus=item["cargo_focus"],
                    weight_priority=item["weight_priority"],
                    order_index=item["order_index"],
                    description=item["description"],
                    fgv_notes=item["fgv_notes"],
                )
                db.add(subj)
                db.flush()
                for idx, t in enumerate(_build_topics_for_subject(item, parsed_sections), start=1):
                    db.add(
                        Topic(
                            subject_id=subj.id,
                            title=t["title"],
                            subtopics=t["subtopics"],
                            source_tag=t["source_tag"],
                            order_index=idx,
                        )
                    )
                for r_idx, res in enumerate(item.get("resources", []), start=1):
                    db.add(
                        StudyResource(
                            subject_id=subj.id,
                            title=res["title"],
                            resource_type=res["resource_type"],
                            provider=res["provider"],
                            url=res["url"],
                            description=res["description"],
                            order_index=r_idx,
                        )
                    )
            else:
                subj.name = item["name"]
                subj.category = item["category"]
                subj.cargo_focus = item["cargo_focus"]
                subj.weight_priority = item["weight_priority"]
                subj.order_index = item["order_index"]
                subj.description = item["description"]
                subj.fgv_notes = item["fgv_notes"]

                # Sync standardized playlist resources while preserving completion state
                desired_resources = item.get("resources", [])
                completed_urls = {r.url for r in subj.resources if r.completed}
                completed_titles = {r.title.lower() for r in subj.resources if r.completed}
                current_sig = [(r.title, r.resource_type, r.provider, r.url, r.order_index) for r in subj.resources]
                desired_sig = [
                    (res["title"], res["resource_type"], res["provider"], res["url"], r_idx)
                    for r_idx, res in enumerate(desired_resources, start=1)
                ]
                if current_sig != desired_sig:
                    db.query(StudyResource).filter(StudyResource.subject_id == subj.id).delete()
                    for r_idx, res in enumerate(desired_resources, start=1):
                        is_done = res["url"] in completed_urls or res["title"].lower() in completed_titles
                        db.add(
                            StudyResource(
                                subject_id=subj.id,
                                title=res["title"],
                                resource_type=res["resource_type"],
                                provider=res["provider"],
                                url=res["url"],
                                description=res["description"],
                                order_index=r_idx,
                                completed=is_done,
                            )
                        )

                # Refresh topics if parsed markdown has more subtopics/topics than DB
                expected_topics = _build_topics_for_subject(item, parsed_sections)
                expected_sub_count = sum(len(t["subtopics"]) for t in expected_topics)
                current_sub_count = sum(len(t.subtopics or []) for t in subj.topics)
                if parsed_sections and (len(subj.topics) != len(expected_topics) or current_sub_count < expected_sub_count):
                    completed_titles = {t.title.lower() for t in subj.topics if t.completed}
                    db.query(Topic).filter(Topic.subject_id == subj.id).delete()
                    for idx, t in enumerate(expected_topics, start=1):
                        db.add(
                            Topic(
                                subject_id=subj.id,
                                title=t["title"],
                                subtopics=t["subtopics"],
                                source_tag=t["source_tag"],
                                order_index=idx,
                                completed=t["title"].lower() in completed_titles,
                            )
                        )
        db.flush()
        all_subjects = {s.slug: s for s in db.query(Subject).all()}
        _sync_questions(db, all_subjects)
        db.commit()
        return

    slug_to_subject: dict[str, Subject] = {}

    for item in SUBJECT_CATALOG:
        subj = Subject(
            slug=item["slug"],
            name=item["name"],
            category=item["category"],
            cargo_focus=item["cargo_focus"],
            weight_priority=item["weight_priority"],
            order_index=item["order_index"],
            description=item["description"],
            fgv_notes=item["fgv_notes"],
        )
        db.add(subj)
        db.flush()
        slug_to_subject[subj.slug] = subj

        for idx, t in enumerate(_build_topics_for_subject(item, parsed_sections), start=1):
            db.add(
                Topic(
                    subject_id=subj.id,
                    title=t["title"],
                    subtopics=t["subtopics"],
                    source_tag=t["source_tag"],
                    order_index=idx,
                )
            )

        for r_idx, res in enumerate(item.get("resources", []), start=1):
            db.add(
                StudyResource(
                    subject_id=subj.id,
                    title=res["title"],
                    resource_type=res["resource_type"],
                    provider=res["provider"],
                    url=res["url"],
                    description=res["description"],
                    order_index=r_idx,
                )
            )

    db.flush()
    _sync_questions(db, slug_to_subject)
    db.commit()


def _resolve_topic_id(topics: list[Topic], topic_tag: str) -> int | None:
    """Find best matching Topic.id for a question's topic_tag."""
    if not topic_tag:
        return None
    tag_low = topic_tag.lower()
    for t in topics:
        if tag_low in t.title.lower() or any(tag_low in s.lower() for s in (t.subtopics or [])):
            return t.id
    return None


def _sync_questions(db: Session, slug_to_subject: dict[str, Subject]) -> None:
    """Idempotently insert or update QUESTIONS_BANK entries and link topic_id."""
    existing_by_stmt = {q.statement: q for q in db.query(Question).all()}
    topics_by_subj = {
        s.id: db.query(Topic).filter(Topic.subject_id == s.id).all()
        for s in slug_to_subject.values()
    }
    for q in QUESTIONS_BANK:
        subj = slug_to_subject.get(q["subject_slug"])
        if not subj:
            continue
        topic_tag = q.get("topic_tag", "")
        is_real = bool(q.get("is_real", "Prova Real" in q.get("orgao", "") or "Prova Oficial" in q.get("orgao", "")))
        topic_id = _resolve_topic_id(topics_by_subj.get(subj.id, []), topic_tag)
        existing = existing_by_stmt.get(q["statement"])
        if existing:
            if topic_tag and not existing.topic_tag:
                existing.topic_tag = topic_tag
            if topic_id and not existing.topic_id:
                existing.topic_id = topic_id
            if existing.is_real != is_real:
                existing.is_real = is_real
            if len(q["explanation"]) > len(existing.explanation):
                existing.explanation = q["explanation"]
            if q.get("fgv_tip") and not existing.fgv_tip:
                existing.fgv_tip = q["fgv_tip"]
            continue
        db.add(
            Question(
                subject_id=subj.id,
                topic_id=topic_id,
                topic_tag=topic_tag,
                banca=q["banca"],
                orgao=q["orgao"],
                year=q["year"],
                cargo=q["cargo"],
                difficulty=q["difficulty"],
                is_real=is_real,
                statement=q["statement"],
                options=q["options"],
                correct_key=q["correct_key"],
                explanation=q["explanation"],
                fgv_tip=q["fgv_tip"],
            )
        )
