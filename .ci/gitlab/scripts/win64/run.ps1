# Run a command with only an allowed set of environment variables.
#
# Usage: & run.ps1 <command> [args...]
#
# The command sees the Windows system variables listed below plus the CI
# variables listed in common/ci_vars.txt and any GIT_* variables; everything else is removed while it
# runs and restored afterwards. Running it in this process keeps its output in
# the caller's pipeline. Exits with the command's exit code.

$ErrorActionPreference = "Stop"

if ($args.Count -lt 1) {
  throw "Usage: run.ps1 <command> [args...]"
}

# Windows System Vars
$windows_vars = @(
  "ALLUSERSPROFILE"
  "APPDATA"
  "CommonProgramFiles"
  "CommonProgramFiles(x86)"
  "CommonProgramW6432"
  "COMPUTERNAME"
  "ComSpec"
  "HOMEDRIVE"
  "HOMEPATH"
  "INCLUDE"
  "LIB"
  "LIBPATH"
  "LOCALAPPDATA"
  "NUMBER_OF_PROCESSORS"
  "OS"
  "Path"
  "PATHEXT"
  "PROCESSOR_ARCHITECTURE"
  "PROCESSOR_IDENTIFIER"
  "PROCESSOR_LEVEL"
  "PROCESSOR_REVISION"
  "ProgramData"
  "ProgramFiles"
  "ProgramFiles(x86)"
  "ProgramW6432"
  "PSModulePath"
  "PUBLIC"
  "SystemDrive"
  "SystemRoot"
  "TEMP"
  "TMP"
  "USERDOMAIN"
  "USERNAME"
  "USERPROFILE"
  "windir"
  "CURL_CA_BUNDLE"
  "HTTP_PROXY"
  "HTTPS_PROXY"
  "NO_PROXY"
)

# PowerShell hashtables ignore case, like Windows variable names
$allowed = @{}
foreach ($var in $windows_vars) {
  $allowed[$var] = $true
}
foreach ($var in Get-Content (Join-Path $PSScriptRoot "..\common\ci_vars.txt")) {
  # Skip empty and comment lines
  $var = $var.Trim()
  if (-not $var -or $var.StartsWith("#")) { continue }
  $allowed[$var] = $true
}

# Allow the runner's git settings, e.g. safe.directory for the build directory
# passed as GIT_CONFIG_COUNT/GIT_CONFIG_KEY_n/GIT_CONFIG_VALUE_n
function Add-GitConfig($allowed) {
  foreach ($var in Get-ChildItem env:GIT_* -ErrorAction SilentlyContinue) {
    $allowed[$var.Name] = $true
  }
}
Add-GitConfig $allowed

$saved = [System.Environment]::GetEnvironmentVariables()
$command = $args[0]
$cmd_args = @($args | Select-Object -Skip 1)
$status = 1
try {
  foreach ($name in @($saved.Keys)) {
    if (-not $allowed.ContainsKey($name)) {
      # Not SetEnvironmentVariable($name, $null): PowerShell passes "" and the name stays
      Remove-Item -LiteralPath "Env:$name" -ErrorAction SilentlyContinue
    }
  }
  $global:LASTEXITCODE = 0
  # Don't pass Stop on, or native stderr output becomes a terminating error
  $ErrorActionPreference = "Continue"
  & $command @cmd_args
  $status = $LASTEXITCODE
} finally {
  foreach ($name in $saved.Keys) {
    [System.Environment]::SetEnvironmentVariable($name, $saved[$name])
  }
}
exit $status
