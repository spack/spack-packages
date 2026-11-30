CI_SCRIPTS_ROOT="$(dirname ${BASH_SOURCE[0]})/../"

while IFS= read -r var; do
  # Skip empty and comment lines
  case "$var" in
    ''|'#'*) continue;;
  esac

  unset "$var"
done <"$CI_SCRIPTS_ROOT/common/secrets_vars.txt"

secret_vars=(
  SSH_AUTH_SOCK
  SSH_AGENT_PID
)

for var in "${secret_vars[@]}"; do
  unset "$var"
done
