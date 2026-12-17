$logDir = "$env:USERPROFILE\recipehub-logs"
$logFile = "$logDir\monitoring.log"

New-Item -ItemType Directory -Force $logDir | Out-Null

$date = Get-Date -Format "yyyy-MM-dd HH:mm:ss"

try {
    $response = Invoke-RestMethod `
        -Uri "http://localhost:8081/health" `
        -TimeoutSec 10 `
        -ErrorAction Stop

    if ($response.status -eq "ok") {
        $message = "$date | OK | RecipeHub operationnel"
    }
    else {
        $message = "$date | ERROR | Statut inattendu"
    }
}
catch {
    $message = "$date | ERROR | RecipeHub indisponible"
}

Add-Content -Path $logFile -Value $message
Write-Host $message
