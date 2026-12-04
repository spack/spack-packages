# Purge the current Spack gpg keyring. Dot-source this script.
#
# With $env:CLEAR_JOB_GPG_HOME set, also purge the per-job public keyring created by
# setup_gpg.ps1.

# Stop the agent for a GPG home and delete it
function Clear-GpgHome($gpg_home) {
  if (-not $gpg_home -or -not (Test-Path -Path $gpg_home -PathType Container)) { return }
  # Stop the agent so it releases its files in the keyring
  if (Get-Command gpgconf -ErrorAction SilentlyContinue) {
    try { gpgconf --homedir "$gpg_home" --kill all 2>&1 | Out-Null } catch { }
  }
  Remove-Item -Path "$gpg_home" -Recurse -Force -ErrorAction SilentlyContinue
  if (Test-Path -Path $gpg_home) { Write-Warning "Failed to remove GPG home $gpg_home" }
}

if ($env:SPACK_GNUPGHOME) {
  Clear-GpgHome $env:SPACK_GNUPGHOME
  Remove-Item -Path "Env:SPACK_GNUPGHOME" -ErrorAction SilentlyContinue
} else {
  Write-Warning "SPACK_GNUPGHOME not set"
}

if ($env:CLEAR_JOB_GPG_HOME) {
  Clear-GpgHome (Join-Path ([System.IO.Path]::GetTempPath()) "spack-build-gpg-$env:CI_JOB_ID")
  Remove-Item -Path "Env:CLEAR_JOB_GPG_HOME" -ErrorAction SilentlyContinue
}

Remove-Item -Path "Function:Clear-GpgHome" -ErrorAction SilentlyContinue
$global:LASTEXITCODE = 0
