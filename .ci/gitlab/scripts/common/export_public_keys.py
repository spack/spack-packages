"""Export every public key in the keyring to the file given as the only argument.

Run with `spack python`. `spack gpg export` with no keys exports only the keys that
have a secret half, which drops the public-only keys used to verify binaries.
"""

import sys

import spack.util.gpg

keys = [str(k) for k in spack.util.gpg.public_keys()]
if not keys:
    sys.exit(0)
spack.util.gpg.export_keys(sys.argv[1], keys)
