#!/bin/bash

# Stop the agent for a GPG home and delete it
_clear_gpg_home() {
  [ -n "$1" ] && [ -d "$1" ] || return 0
  gpgconf --homedir "$1" --kill all 2>/dev/null || true
  rm -rf "$1"
}

# Purge the current Spack gpg keyring
if [ -n "$SPACK_GNUPGHOME" ]; then
  _clear_gpg_home "$SPACK_GNUPGHOME"
  unset SPACK_GNUPGHOME
else
  echo "SPACK_GNUPGHOME not set" 1>&2
fi

# Also purge the per-job public keyring created by setup_gpg.sh
if [ -n "$CLEAR_JOB_GPG_HOME" ]; then
  _clear_gpg_home "${TMPDIR:-/tmp}/spack-build-gpg-${CI_JOB_ID}"
fi

unset -f _clear_gpg_home
