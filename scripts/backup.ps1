$ErrorActionPreference = "Stop"

$backupDir = "$env:USERPROFILE\recipehub-backups"
New-Item -ItemType Directory -Force $backupDir | Out-Null

$date = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
$file = "$backupDir\recipes_$date.db"

docker exec recipehub-app python -c "import sqlite3; s=sqlite3.connect('/app/recipes.db'); d=sqlite3.connect('/tmp/backup.db'); s.backup(d); d.close(); s.close()"

if ($LASTEXITCODE -ne 0) {
    throw "Echec de la sauvegarde SQLite"
}

docker cp recipehub-app:/tmp/backup.db "$file"

if ($LASTEXITCODE -ne 0) {
    throw "Echec de la copie"
}

Write-Host "Sauvegarde reussie : $file"
