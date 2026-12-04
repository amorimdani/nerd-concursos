$TaskName = "MonitorConcursosBacenTelegram"
$PythonExe = "C:\Projetos\bacen\backend\.venv\Scripts\python.exe"
$ScriptPath = "C:\Projetos\bacen\scripts\monitor_concursos.py"
$LogPath = "C:\Projetos\bacen\scripts\monitor.log"

$Action = New-ScheduledTaskAction `
    -Execute "cmd.exe" `
    -Argument "/c `"$PythonExe`" `"$ScriptPath`" >> `"$LogPath`" 2>&1"

# Roda todos os dias as 08:00
$Trigger = New-ScheduledTaskTrigger -Daily -At 08:00
$Settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries

Register-ScheduledTask `
    -TaskName $TaskName `
    -Action $Action `
    -Trigger $Trigger `
    -Settings $Settings `
    -Description "Monitora diariamente BACEN 2026/2027 e concursos similares (>=15k) e envia novidades no Telegram" `
    -Force

Write-Host "Tarefa agendada '$TaskName' criada com sucesso (diariamente as 08:00)."
