CI_SCRIPTS_ROOT="$(dirname "${BASH_SOURCE[0]}")/../"

if ! command -v spack >/dev/null; then
  echo "Cannot find spack command."
  return 1;
fi

# Make a tempdir for trusting keys to
if ! gpg_home="$(mktemp -d)"; then
  echo "ERROR: Failed to create a temporary GPG home" >&2
  return 1
fi
export SPACK_GNUPGHOME="$gpg_home"
while IFS= read -r keyfile; do
  if [[ -r "$CI_GPG_KEY_ROOT/$keyfile" ]]; then
    spack gpg trust -y "$CI_GPG_KEY_ROOT/$keyfile" || true
  fi
done <"$CI_SCRIPTS_ROOT/common/gpg_key_files.txt"
unset CI_GPG_KEY_ROOT

# Give the build a keyring with the public keys only
if [[ ! -z "$GPG_STRIP_SECRETS" ]]; then
  # Export the public keys only
  if ! export_dir="$(mktemp -d)"; then
    echo "ERROR: Failed to create a temporary directory for the public keys" >&2
    # Stop using the keyring that holds secret keys
    . "${CI_SCRIPTS_ROOT}/unix/clear_gpg.sh"
    return 1
  fi
  keyfile="$export_dir/public_keys"
  export_failed=""
  spack python "${CI_SCRIPTS_ROOT}/common/export_public_keys.py" "$keyfile" || export_failed=1

  . "${CI_SCRIPTS_ROOT}/unix/clear_gpg.sh"

  # Make a new keyring at the per-job location and trust the public keys only.
  # clear_gpg.sh removes it when CLEAR_JOB_GPG_HOME is set.
  export SPACK_GNUPGHOME="${TMPDIR:-/tmp}/spack-build-gpg-${CI_JOB_ID}"
  mkdir -p -m 700 "$SPACK_GNUPGHOME"
  if [[ -n "$export_failed" ]]; then
    echo "ERROR: Failed to export the public keys, signed binaries cannot be verified" >&2
  elif [[ -s "$keyfile" ]]; then
    spack gpg trust -y "$keyfile" || true
  else
    echo "WARNING: No public keys to trust, signed binaries cannot be verified" >&2
  fi
  rm -rf "$export_dir"
fi
