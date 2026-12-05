# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import functools
import os
import re
import subprocess
import sys

from spack_repo.builtin.build_systems.bundle import BundlePackage

from spack.package import *

# Patterns for environment variable names (any case) that are likely secrets or point
# to secrets. Not audited: passing this check does not mean nothing else leaks.
ENV_SECRETS = tuple(
    re.compile(p, re.IGNORECASE)
    for p in (
        r".*TOKEN.*",
        r".*SECRET.*",
        r".*PASSWORD.*",
        r".*PASSWD.*",
        r".*API_KEY.*",
        r".*ACCESS_KEY.*",
        r".*PRIVATE_KEY.*",
        r".*CREDENTIAL.*",
        r"AWS_.*",
        r"GOOGLE_.*",
        r"GCLOUD_.*",
        r"CLOUDSDK_.*",
        r"GCS_.*",
        r"BOTO_CONFIG",
        r"BOTO_PATH",
        r"SSH_AUTH_SOCK",
        r"SSH_AGENT_PID",
        r"GPG_AGENT_INFO",
        r"KRB5CCNAME",
    )
)

# CI variables whose names match ENV_SECRETS but hold no secret
NOT_SECRETS = (
    "OIDC_TOKEN_AUDIENCE",
    "SPACK_CI_DEFER_CREDENTIALS",
    "SPACK_CI_CREDENTIALS_DURATION",
    "AWS_REGION",
    "AWS_DEFAULT_REGION",
    "AWS_ROLE_ARN",
    "FF_GIT_URLS_WITHOUT_TOKENS",
    "FF_DISABLE_AUTOMATIC_TOKEN_ROTATION",
    "FF_MASK_ALL_DEFAULT_TOKENS",
    "FF_SECRET_RESOLVING_FAILS_IF_MISSING",
)

# Where runners mount GPG keys (CI_GPG_KEY_ROOT in the CI configs). setup_gpg unsets
# CI_GPG_KEY_ROOT before the build, so the known locations are listed here.
KEY_MOUNTS = (
    "/mnt/key",  # Linux and macOS
    "/etc/protected-runner",  # Cray
    "C:\\key",  # Windows
)

# Credential files a build could read
CREDENTIAL_FILES = (
    "~/.aws/config",
    "~/.aws/credentials",
    "~/.docker/config.json",
    "~/.netrc",
    "~/.git-credentials",
)


# Credentials embedded in a URL, e.g. https://gitlab-ci-token:<token>@host
URL_CREDENTIALS = re.compile(r"[a-z][a-z0-9+.-]*://[^/\s:@]+:[^/\s@]+@", re.IGNORECASE)

# User prefix
USER_PREFIX = re.compile(r"^~([a-zA-Z0-9_\-\.]*)")


@functools.lru_cache(maxsize=None)
def _list_users():
    """Return list of user names and home directories."""
    users = []
    if sys.platform == "linux":
        try:
            proc = subprocess.run(["getent", "passwd"], stdout=subprocess.PIPE, check=False)
            for uinfo in proc.stdout.decode().splitlines():
                uparts = uinfo.split(":")
                uname, uroot = uparts[0], uparts[5]
                # Cannot read the user root, continue
                if not os.access(os.path.join(uroot), os.R_OK):
                    continue
                users.append((uname, uroot))
        except FileNotFoundError:
            print("getent missing from system, only resolving default user.")
    elif sys.platform == "darwin":
        for user in os.listdir("/Users/"):
            home = "/Users/" + user
            # Skip non-home directories
            if user == "Shared" or not os.path.isdir(home):
                continue

            users.append((user, home))

    return dict(users)


def _expandusers(path):
    m = USER_PREFIX.match(path)
    if not m:
        return [path]

    all_users = _list_users()
    user = m.groups()[0]
    if user:
        home = all_users.get(user)
        if not home:
            # Did not detect a home ourselves, try it with builtin
            return [os.path.expanduser(path)]
        else:
            return [USER_PREFIX.sub(home, path)]

    # Expand all users as well as the system default
    return set(
        [USER_PREFIX.sub(prefix, path) for prefix in all_users.values()]
        + [os.path.expanduser(path)]
    )


def _has_url_credentials(path, max_size=1 << 20):
    """True if a small, readable file holds credentials in a URL."""
    try:
        if not os.path.isfile(path) or os.path.getsize(path) > max_size:
            return False
        with open(path, errors="replace") as f:
            return bool(URL_CREDENTIALS.search(f.read()))
    except OSError:
        return False


def _has_secret_keys(gnupghome):
    """True if a GnuPG home holds secret keys."""
    keys_dir = os.path.join(gnupghome, "private-keys-v1.d")
    # only *.key files; gpg-agent also leaves lock files here
    if os.path.isdir(keys_dir) and any(f.endswith(".key") for f in os.listdir(keys_dir)):
        return True
    secring = os.path.join(gnupghome, "secring.gpg")
    return os.path.isfile(secring) and os.path.getsize(secring) > 0


def _readable_files(directory):
    """Files under a directory that this process can read."""
    found = []
    for root, _, files in os.walk(directory):
        found.extend(
            os.path.join(root, f) for f in files if os.access(os.path.join(root, f), os.R_OK)
        )
    return found


class LeakCheck(BundlePackage):
    """This is a package meant to test if secrets are being leaked into build environments

    Note: This package requires that the builtin repo is also in the python path
    """

    homepage = "https://www.spack.io"
    maintainers("kwryankrattiger")

    # This package has the same license as Spack
    license("Apache-2.0 OR MIT")

    version("0.1.0")
    redistribute(binary=False)

    def install(self, *args):
        """This install method fails when secrets are detected."""
        # secrets that are accessible that should not be; error if detected
        leaked = []
        # files the build can read but the job can't hide; reported, not failed
        exposed = []

        #######################################################################
        # Known Environment Variables
        #######################################################################
        # names only; never print values
        leaked.extend(
            f"environment variable {var}"
            for var in sorted(os.environ)
            if var.upper() not in NOT_SECRETS and any(p.fullmatch(var) for p in ENV_SECRETS)
        )

        #######################################################################
        # Environment Variables w/ Authenticated URLS
        #######################################################################
        # tokens also hide in URL values, e.g. CI_REPOSITORY_URL
        leaked.extend(
            f"credentials in URL in environment variable {var}"
            for var, value in sorted(os.environ.items())
            if URL_CREDENTIALS.search(value)
        )

        #######################################################################
        # Credential Files
        #######################################################################
        for credential_path in CREDENTIAL_FILES:
            for path in _expandusers(credential_path):
                if os.path.isfile(path) and os.access(path, os.R_OK):
                    leaked.append(f"credential file {path}")

        #######################################################################
        # Gitlab Artifacts
        #######################################################################
        # the runner's git config: the clone's, and includes under <project>.tmp
        project_dir = os.environ.get("CI_PROJECT_DIR")
        if project_dir:
            paths = [os.path.join(project_dir, ".git", "config")]
            for root, _, files in os.walk(project_dir + ".tmp"):
                paths.extend(os.path.join(root, f) for f in files)
            leaked.extend(f"credentials in URL in {p}" for p in paths if _has_url_credentials(p))

        #######################################################################
        # GPG Keyrings
        #######################################################################
        # Search gpg roots for secrets
        # List of (<path>, <source>)
        gpg_homes = {}
        # the keyring the build uses must hold no secret keys
        build_home = os.environ.get("SPACK_GNUPGHOME")
        if build_home:
            gpg_homes[build_home] = "SPACK_GNUPGHOME"

        # the user's own keyring, e.g. on shell runners
        for home in sorted({os.environ.get("GNUPGHOME"), *_expandusers("~/.gnupg")} - {None}):
            if home not in gpg_homes:
                gpg_homes[home] = "GPG Default"

        # the keyring after_script signs with still holds the signing key:
        # Spack's default, or $CI_PROJECT_DIR/.gpg on macOS
        root = os.environ.get("SPACK_ROOT")
        homes = [os.path.join(root, "opt", "spack", "gpg") if root else None]
        homes.append(os.path.join(project_dir, ".gpg") if project_dir else None)
        for home in homes:
            if home and home not in gpg_homes:
                gpg_homes[home] = "Spack GPG Default"

        for home in gpg_homes:
            if _has_secret_keys(home):
                leaked.append(f"GPG Secret keys related to {gpg_homes[home]} found at {home}")

        #######################################################################
        # Mounted Secrets (exposed)
        #######################################################################
        key_dir = {os.environ.get("CI_GPG_KEY_ROOT")} - {None}
        for key_root in set(KEY_MOUNTS) | key_dir:
            if os.path.isdir(key_root):
                exposed.extend(f"key file {f} is readable" for f in _readable_files(key_root))

        if exposed:
            tty.warn("Build can read:\n" + "".join(f"\t- {x}\n" for x in sorted(set(exposed))))
        if leaked:
            raise InstallError("Secrets are leaking:\n" + "".join(f"\t- {x}\n" for x in leaked))
