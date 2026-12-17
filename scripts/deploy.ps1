param(
    [Parameter(Mandatory=$true)]
    [string]$Image
)

$ErrorActionPreference = "Stop"
$env:RECIPE_IMAGE = $Image

docker compose -p recipehub pull
if ($LASTEXITCODE -ne 0) {
    throw "Echec du telechargement"
}

docker compose -p recipehub up -d --wait
if ($LASTEXITCODE -ne 0) {
    throw "Echec du deploiement"
}