# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import json
import shlex

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class SocialmediascraperMcp(Package):
    """MIT Node stdio MCP client for SocialMediaScraper request planning.

    Search, inspect and preview a dated 197-operation catalog without provider
    credentials. Real social-data execution is a separate paid service and is
    disabled by default; this package does not grant API credits or access.
    """

    homepage = "https://socialmediascraper.org/"
    url = "https://github.com/aistudio12/socialmediascraper-mcp-node/releases/download/v0.1.1/socialmediascraper-mcp-0.1.1.tgz"

    maintainers("shisan12323")
    license("MIT")

    version("0.1.1", sha256="98d24faf67114de1596645e40f5808fe514c0acec27a0b8c410aa735439fcc0e")

    depends_on("node-js@20:", type=("build", "run"))
    depends_on("npm@10:", type="build")

    # The development archive excludes its immutable npm lock and stdio test.
    # Fetch their original fixed source snapshot rather than resolving latest.
    resource(
        name="upstream-metadata",
        url="https://github.com/aistudio12/socialmediascraper-mcp-node/archive/bd8a209862a32f5e713006b0451aa5ee10a4c816.tar.gz",
        sha256="9886a3f4bdc1f640d1734834692878d44a5a3bfdfb4e3022ab0a38f10537c457",
        destination="spack-resources",
        placement="upstream",
    )

    sanity_check_is_file = [
        "bin/socialmediascraper-mcp",
        "libexec/socialmediascraper-mcp/src/cli.js",
        "libexec/socialmediascraper-mcp/npm-shrinkwrap.json",
    ]

    def install(self, spec, prefix):
        metadata = join_path(
            self.stage.source_path, "spack-resources", "upstream", "examples", "homebrew"
        )
        app = join_path(prefix.libexec, "socialmediascraper-mcp")
        mkdirp(app)
        for filename in (
            "package.json",
            "README.md",
            "LICENSE",
            "PROVENANCE.json",
            "PRIVACY.md",
            "PUBLICATION_STATUS.md",
            "SECURITY.md",
        ):
            install(filename, join_path(app, filename))
        install_tree("src", join_path(app, "src"))
        install_tree("catalog", join_path(app, "catalog"))
        install(join_path(metadata, "npm-shrinkwrap.json"), join_path(app, "npm-shrinkwrap.json"))
        # npm12 reads package-lock.json; use the original verified lock bytes.
        install(join_path(metadata, "npm-shrinkwrap.json"), join_path(app, "package-lock.json"))

        # Preserve exact source and install only integrity-locked production
        # dependencies. Do not execute dependency lifecycle scripts.
        npm = Executable(join_path(spec["npm"].prefix.bin, "npm"))
        for kind in ("user", "global"):
            config = join_path(self.stage.path, "npm-" + kind + "config")
            with open(config, "w", encoding="utf-8"):
                pass
            npm.add_default_env("NPM_CONFIG_" + kind.upper() + "CONFIG", config)
        npm.add_default_env("NPM_CONFIG_CACHE", join_path(self.stage.path, "npm-cache"))
        npm.add_default_env("NODE_AUTH_TOKEN", "")
        npm.add_default_env("NPM_TOKEN", "")
        with working_dir(app):
            npm("ci", "--omit=dev", "--ignore-scripts", "--no-audit", "--no-fund")
        with open(join_path(app, "npm-shrinkwrap.json"), "rb") as original:
            with open(join_path(app, "package-lock.json"), "rb") as compatible:
                if original.read() != compatible.read():
                    raise InstallError("Compatibility lock differs from original verified bytes")
        with open(join_path(app, "npm-shrinkwrap.json"), encoding="utf-8") as stream:
            lock = json.load(stream)
        for directory, info in lock["packages"].items():
            if directory and not info.get("dev"):
                with open(join_path(app, directory, "package.json"), encoding="utf-8") as stream:
                    installed = json.load(stream)
                if installed["version"] != info["version"]:
                    raise InstallError(
                        "Installed dependency differs from immutable lock: " + directory
                    )

        mkdirp(prefix.bin)
        command = join_path(prefix.bin, "socialmediascraper-mcp")
        with open(command, "w", encoding="utf-8") as stream:
            stream.write(
                "#!/bin/sh\nexec "
                + shlex.quote(str(spec["node-js"].prefix.bin.node))
                + " "
                + shlex.quote(join_path(app, "src", "cli.js"))
                + ' "$@"\n'
            )
        set_executable(command)
        tests = join_path(prefix.share, "socialmediascraper-mcp")
        mkdirp(tests)
        install(join_path(metadata, "smoke.cjs"), join_path(tests, "smoke.cjs"))

    def test_mcp_stdio(self):
        """Verify local catalog, preview and disabled execution without provider calls."""
        node = Executable(str(self.spec["node-js"].prefix.bin.node))
        node(
            join_path(self.prefix.share, "socialmediascraper-mcp", "smoke.cjs"),
            join_path(self.prefix.bin, "socialmediascraper-mcp"),
        )
