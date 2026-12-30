#!/bin/bash
CI_SCRIPTS_ROOT="$(dirname "${BASH_SOURCE[0]}")/../"

env_flags=(-i)
add_var() {
  if [ -n "${!1+x}" ]; then
    env_flags+=("$1=${!1}")
  fi
}

# Unix System Vars
unix_vars=(
  DISPLAY
  HOME
  LMOD_DIR
  LOGNAME
  MODULEPATH
  MODULEPATH_ROOT
  NO_PROXY
  PATH
  PWD
  SHELL
  TERM
  TMPDIR
  USER
  # Respect runner network config
  HTTPS_PROXY
  HTTP_PROXY
  http_proxy
  https_proxy
  no_proxy
)
for var in "${unix_vars[@]}"; do
  add_var "$var"
done

while IFS= read -r var; do
  # Skip empty and comment lines
  case "$var" in
    ''|'#'*) continue;;
  esac

  add_var "$var"
done <"$CI_SCRIPTS_ROOT/common/ci_vars.txt"

env "${env_flags[@]}" "$@"
