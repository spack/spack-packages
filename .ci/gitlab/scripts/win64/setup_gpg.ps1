# Trust the mounted CI keys into a temporary keyring. Dot-source this script.
#
# With $env:GPG_STRIP_SECRETS set, the keyring is replaced by one holding only the
# public keys.

if (-not (Get-Command spack.ps1 -ErrorAction SilentlyContinue)) {
  throw "Cannot find spack command."
}

function New-GpgTempDir {
  $path = Join-Path ([System.IO.Path]::GetTempPath()) ([System.Guid]::NewGuid().ToString("N"))
  try {
    (New-Item -ItemType Directory -Path $path -ErrorAction Stop).FullName
  } catch {
    $null
  }
}

function Invoke-GpgTrust($keyfile) {
  try {
    spack.ps1 gpg trust -y "$keyfile"
    if ($LASTEXITCODE) { Write-Warning "Failed to trust $keyfile" }
  } catch {
    Write-Warning "Failed to trust ${keyfile}: $_"
  }
}

# Make a tempdir for trusting keys to
$gpg_home = New-GpgTempDir
if (-not $gpg_home) {
  Write-Warning "Failed to create a temporary GPG home"
  return
}
$env:SPACK_GNUPGHOME = $gpg_home
if ($env:CI_GPG_KEY_ROOT) {
  foreach ($gpg_keyfile in Get-Content (Join-Path $PSScriptRoot "..\common\gpg_key_files.txt")) {
    $gpg_keyfile = $gpg_keyfile.Trim()
    if (-not $gpg_keyfile -or $gpg_keyfile.StartsWith("#")) { continue }

    $gpg_keypath = Join-Path $env:CI_GPG_KEY_ROOT $gpg_keyfile
    if (Test-Path -Path $gpg_keypath -PathType Leaf) {
      Invoke-GpgTrust $gpg_keypath
    }
  }
}
Remove-Item -Path "Env:CI_GPG_KEY_ROOT" -ErrorAction SilentlyContinue

# Give the build a keyring with the public keys only
if ($env:GPG_STRIP_SECRETS) {
  Remove-Item -Path "Env:GPG_STRIP_SECRETS" -ErrorAction SilentlyContinue

  # Export the public keys only
  $gpg_export_dir = New-GpgTempDir
  if (-not $gpg_export_dir) {
    Write-Warning "Failed to create a temporary directory for the public keys"
    # Stop using the keyring that holds secret keys
    . (Join-Path $PSScriptRoot "clear_gpg.ps1")
    return
  }
  $gpg_public_keys = Join-Path $gpg_export_dir "public_keys"
  $gpg_export_failed = $false
  try {
    spack.ps1 python (Join-Path $PSScriptRoot "..\common\export_public_keys.py") "$gpg_public_keys"
    # A failing native command sets LASTEXITCODE instead of throwing
    if ($LASTEXITCODE) { $gpg_export_failed = $true }
  } catch {
    Write-Warning "Failed to export public keys: $_"
    $gpg_export_failed = $true
  }

  . (Join-Path $PSScriptRoot "clear_gpg.ps1")

  # Make a new keyring at the per-job location and trust the public keys only.
  # clear_gpg.ps1 removes it when CLEAR_JOB_GPG_HOME is set.
  $env:SPACK_GNUPGHOME = Join-Path ([System.IO.Path]::GetTempPath()) "spack-build-gpg-$env:CI_JOB_ID"
  New-Item -ItemType Directory -Path $env:SPACK_GNUPGHOME -Force | Out-Null
  if ($gpg_export_failed) {
    Write-Warning "ERROR: Failed to export the public keys, signed binaries cannot be verified"
  } elseif ((Test-Path -Path $gpg_public_keys -PathType Leaf) -and (Get-Item $gpg_public_keys).Length -gt 0) {
    Invoke-GpgTrust $gpg_public_keys
  } else {
    Write-Warning "No public keys to trust, signed binaries cannot be verified"
  }
  Remove-Item -Path $gpg_export_dir -Recurse -Force -ErrorAction SilentlyContinue
}

# Trust failures are not fatal; do not leave a failing exit code behind
$global:LASTEXITCODE = 0
