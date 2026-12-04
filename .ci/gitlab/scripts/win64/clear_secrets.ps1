# Drop CI secrets from the environment. Dot-source this script.

foreach ($var in Get-Content (Join-Path $PSScriptRoot "..\common\secrets_vars.txt")) {
  $var = $var.Trim()
  # Skip empty and comment lines
  if (-not $var -or $var.StartsWith("#")) { continue }

  Remove-Item -Path "Env:$var" -ErrorAction SilentlyContinue
}

$global:LASTEXITCODE = 0
