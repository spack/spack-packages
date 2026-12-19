#!/bin/sh
# Run a command in an environment that only has the variables listed below and
# in common/ci_vars.txt, for those that are set.
set -e

# Unix system variables, and the runner's network config
vars="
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
HTTPS_PROXY
HTTP_PROXY
http_proxy
https_proxy
no_proxy
$(cat "$(dirname "$0")/../common/ci_vars.txt")
"

# Prepend NAME=VALUE to the command for every variable that is set
for var in $vars; do
  eval "[ -z \"\${$var+x}\" ] || set -- \"$var=\${$var}\" \"\$@\""
done

exec env -i "$@"
