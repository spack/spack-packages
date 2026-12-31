# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import platform
import re

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *

_versions = {
    "avx2-7.0.0": {
        "Linux-x86_64": "e9b0d37b08662b37a185b6f3a3746783974eaebf480bdbfc9ea5c148c181eb94"
    },
    "7.0.0": {
        "Linux-aarch64": "913e1ae254b1dc9f436dbdefab953f46fed04b97c06e10a53a3b8a44103eb00f",
        "Linux-x86_64": "b3737c9aea664aff41f0bb13ce9f5f57c8d9c804ae02167fde0289ba359a4890",
    },
    "avx2-6.1.1": {
        "Linux-x86_64": "5eaf676f9711a38835d609264321a30266b487b65477547802dedee982bc82d5"
    },
    "6.1.1": {
        "Linux-aarch64": "927c9f165ac6ec7547d543215a5d02c662c691c1659ba5bcd3d687817e8a6757",
        "Linux-x86_64": "a0bc1d6d2c3c00620367bbc5dbf2b3a7018abc92d1ff65f06cec46f75350b9be",
    },
    "avx2-6.0.1": {
        "Linux-x86_64": "f31f98256a0c6727b6ddfe50aa3ac64c45549981138d670a57e90114b4b9c9d2"
    },
    "6.0.1": {
        "Linux-aarch64": "0699cbccb6dbee66e14e69c4bb1300b35820b4222afdd7371e50aa23fe28be48",
        "Linux-x86_64": "5e9b49588375e0ce5bc32767127cc725f5425917804042cdecdfd5c6b965ef61",
    },
    "avx2-6.0.0": {
        "Linux-x86_64": "02c21294efe7b1b721e26cb90f98ee15ad682d02807201b7d217dfe67905a2fd"
    },
    "6.0.0": {"Linux-x86_64": "219bd1deb6d64a63cb72471926cb81665cbbcdec19f9c9549761be67d49a29c6"},
    "5.0.4": {"Linux-x86_64": "c4ea5aea60da7bcb18a6b7042609206fbeb2a765c6fa958c5689d450b588b036"},
    "5.0.3": {"Linux-x86_64": "b8b9076d1711150a6d6cb3eb30b18e2782fa847c5a86d8404b9339faef105043"},
    "4.2.1": {"Linux-x86_64": "a84b6d2706f0ddb2f3750951864502a5c49d081836b00164448b1d81c577f51a"},
    "4.2.0": {"Linux-x86_64": "01096466e41a5232e5a18af7400e48c02a6e489f0d5d668a90cdd2746e8e22e2"},
}


class Orca(Package):
    """An ab initio, DFT and semiempirical SCF-MO package

    Note: Orca is licensed software. You will need to create an account
    on the Orca homepage and download Orca yourself. Spack will search
    your current directory for the download file. Alternatively, add this
    file to a mirror so that Spack can find it. For instructions on how to
    set up a mirror, see https://spack.readthedocs.io/en/latest/mirrors.html"""

    homepage = "https://cec.mpg.de"
    maintainers("snehring")
    manual_download = True

    license("LGPL-2.1-or-later")

    for ver, packages in _versions.items():
        key = "{0}-{1}".format(platform.system(), platform.machine())
        sha_val = packages.get(key)
        if sha_val:
            version(ver, sha256=sha_val, deprecated=packages.get("deprecated", False))

    variant(
        "bind_libs",
        default=False,
        when="platform=linux",
        description="Link executables to their libraries by absolute path, instead of "
        "searching for them in LD_LIBRARY_PATH on every launch",
    )

    depends_on("libevent", type="run")
    depends_on("libpciaccess", type="run")
    # patchelf 0.17.2 and unpatched 0.19.2 produce executables that crash in ld.so
    depends_on("patchelf@0.19.1:", type="build", when="+bind_libs")

    # Map Orca version with the required OpenMPI version
    # OpenMPI@4.1.1 has issues in pmix environments, hence 4.1.2 here
    openmpi_versions = {
        "4.2.0": "3.1.4",
        "4.2.1": "3.1.4",
        "5.0.3": "4.1.2",
        "5.0.4": "4.1.2",
        "6.0.0": "4.1.6",
        "6.0.1": "4.1.6",
        "6.1.1": "4.1.8",
        "7.0.0": "4.1.8",
        "avx2-6.0.0": "4.1.6",
        "avx2-6.0.1": "4.1.6",
        "avx2-6.1.1": "4.1.8",
        "avx2-7.0.0": "4.1.8",
    }
    for orca_version, openmpi_version in openmpi_versions.items():
        depends_on(
            "openmpi@{0}".format(openmpi_version), type="run", when="@{0}".format(orca_version)
        )

    def url_for_version(self, version):
        openmpi_version = self.openmpi_versions[version.string].replace(".", "")
        if openmpi_version == "412":
            openmpi_version = "411"

        ver_parts = version.string.split("-")
        ver_underscored = ver_parts[-1].replace(".", "_")
        features = ver_parts[:-1]
        orca_arch = "linux_x86-64"
        if platform.system() == "Linux" and platform.machine() == "aarch64":
            # ORCA 7 renamed the ARM archives from arm64 to aarch64
            orca_arch = (
                "linux_aarch64" if Version(ver_parts[-1]) >= Version("7") else "linux_arm64"
            )
        feat = "_avx2" if "avx2" in features else ""
        url = f"file://{os.getcwd()}/orca_{ver_underscored}_{orca_arch}_shared_openmpi{openmpi_version}{feat}.tar.xz"

        if self.spec.satisfies("@=avx2-6.0.0"):
            url = f"file://{os.getcwd()}/orca_{ver_underscored}_{orca_arch}_avx2_shared_openmpi{openmpi_version}.tar.xz"

        return url

    def install(self, spec, prefix):
        mkdirp(prefix.bin)

        install_tree(".", prefix.bin)

        # Check "mpirun" usability when building against OpenMPI
        # with Slurm scheduler and add a "mpirun" wrapper that
        # calls "srun" if need be
        if "^openmpi ~legacylaunchers schedulers=slurm" in self.spec:
            mpirun_srun = join_path(os.path.dirname(__file__), "mpirun_srun.sh")
            install(mpirun_srun, prefix.bin.mpirun)

    @property
    def _library_dirs(self):
        """Directories where the ORCA executables find their libraries without
        bind_libraries, in LD_LIBRARY_PATH order"""
        spec = self.spec
        return [
            spec["openmpi"].prefix.lib,
            spec["libpciaccess"].prefix.lib,
            spec["libevent"].prefix.lib,
            self.prefix.bin,
        ]

    @when("~bind_libs")
    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        for path in reversed(self._library_dirs):
            env.prepend_path("LD_LIBRARY_PATH", path)

    @run_after("install", when="+bind_libs")
    def bind_libraries(self):
        """Replace the library names in DT_NEEDED with absolute paths.

        ORCA runs its executables very frequently, and each launch looks for every
        library in the RPATH and LD_LIBRARY_PATH directories, which generates a lot of
        metadata traffic on shared filesystems. The dynamic loader opens libraries
        with an absolute path directly. The libraries they need in turn (e.g. those
        of Open MPI) are added to the executables too, so they're already loaded when
        requested by name."""
        # Only bind libraries installed by Spack or found through the old
        # LD_LIBRARY_PATH (e.g. an external openmpi), leave system libraries alone
        prefixes = [self.prefix] + self._library_dirs
        prefixes += [
            dep.prefix
            for dep in self.spec.traverse(root=False, deptype=("link", "run"))
            if not dep.external
        ]
        prefixes = tuple(os.path.join(p, "") for p in prefixes)

        ldd = which("ldd", required=True)
        patchelf = which("patchelf", required=True)
        env = {"LD_LIBRARY_PATH": ":".join(self._library_dirs)}
        for name in sorted(os.listdir(self.prefix.bin)):
            exe = join_path(self.prefix.bin, name)
            if not os.path.isfile(exe) or os.path.islink(exe):
                continue
            out = ldd(exe, output=str, error=str, fail_on_error=False, extra_env=env)
            libs = re.findall(r"^\s*(\S+) => (/\S+)", out, re.MULTILINE)
            if not libs:
                continue  # not a dynamic executable

            needed = patchelf("--print-needed", exe, output=str).split()
            args = []
            for lib, path in libs:
                if not path.startswith(prefixes):
                    continue
                if lib in needed:
                    args.extend(["--replace-needed", lib, path])
                else:
                    args.extend(["--add-needed", path])
            if not args:
                continue
            # The RPATH ($ORIGIN/lib) only holds ORCA libraries, which are bound now,
            # unless it also points to libraries the user has to provide, e.g. libtorch
            # for otool_skala in $ORIGIN/lib/libtorch
            if not re.search(r"=> not found", out):
                args.append("--remove-rpath")
            patchelf(*args, exe)
