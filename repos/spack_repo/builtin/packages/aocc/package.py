# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import glob
import os

from spack_repo.builtin.build_systems.compiler import CompilerPackage
from spack_repo.builtin.build_systems.generic import Package
from spack_repo.builtin.packages.llvm.package import LlvmDetection

from spack.package import *


class Aocc(Package, LlvmDetection, CompilerPackage):
    """
    The AOCC compiler system is a high performance, production quality code
    generation tool.  The AOCC environment provides various options to developers
    when building and optimizing C, C++, and Fortran applications targeting 32-bit
    and 64-bit Linux platforms.  The AOCC compiler system offers a high level of
    advanced optimizations, multi-threading and processor support that includes
    global optimization, vectorization, inter-procedural analyses, loop
    transformations, and code generation.  AMD also provides highly optimized
    libraries, which extract the optimal performance from each x86 processor core
    when utilized.  The AOCC Compiler Suite simplifies and accelerates development
    and tuning for x86 applications.

    Installation requires acceptance of the EULA by setting the +license-agreed variant.
    https://www.amd.com/en/developer/aocc/aocc-compiler/eula.html

    Example for installation: \'spack install aocc +license-agreed\'

    AOCC 6.0 and later ship two driver sets, selected with the ``frontend``
    variant when building applications.
    """

    _name = "aocc"
    homepage = "https://www.amd.com/en/developer/aocc.html"

    maintainers("amd-toolchain-support")

    redistribute(source=False, binary=False)
    license("LicenseRef-AMD-Proprietary", checked_by="tgamblin")

    version(
        ver="6.0.0",
        sha256="28b97b6c5d8ea6b3ea08a5e52b2c784d41dddb655e2251bdddd6932ef1888d92",
        url="https://download.amd.com/developer/eula/aocc/aocc-6-0/aocc-compiler-6.0.0.tar",
    )
    version(
        ver="5.2.0",
        sha256="f98af7e2ae8801dd4ba443520653acb739536a86c2a1caf096310c3cfd554ca0",
        url="https://download.amd.com/developer/eula/aocc/aocc-5-2/aocc-compiler-5.2.0.tar",
    )
    version(
        ver="5.1.0",
        sha256="3ccb56e399c66e10d437feb24b73552bc560210f7606d2609c06a7ef35d22c69",
        url="https://download.amd.com/developer/eula/aocc/aocc-5-1/aocc-compiler-5.1.0.tar",
    )
    version(
        ver="5.0.0",
        sha256="966fac2d2c759e9de6e969c10ada7a7b306c113f7f1e07ea376829ec86380daa",
        url="https://download.amd.com/developer/eula/aocc/aocc-5-0/aocc-compiler-5.0.0.tar",
    )
    version(
        ver="4.2.0",
        sha256="ed5a560ec745b24dc0685ccdcbde914843fb2f2dfbfce1ba592de4ffbce1ccab",
        url="https://download.amd.com/developer/eula/aocc/aocc-4-2/aocc-compiler-4.2.0.tar",
    )
    version(
        ver="4.1.0",
        sha256="5b04bfdb751c68dfb9470b34235d76efa80a6b662a123c3375b255982cb52acd",
        url="https://download.amd.com/developer/eula/aocc/aocc-4-1/aocc-compiler-4.1.0.tar",
    )
    version(
        ver="4.0.0",
        sha256="2729ec524cbc927618e479994330eeb72df5947e90cfcc49434009eee29bf7d4",
        url="https://download.amd.com/developer/eula/aocc-compiler/aocc-compiler-4.0.0.tar",
    )
    version(
        ver="3.2.0",
        sha256="8493525b3df77f48ee16f3395a68ad4c42e18233a44b4d9282b25dbb95b113ec",
        url="https://download.amd.com/developer/eula/aocc-compiler/aocc-compiler-3.2.0.tar",
    )

    provides("c", "cxx")
    provides("fortran")

    # Licensing
    license_url = "https://www.amd.com/en/developer/aocc/aocc-compiler/eula.html"

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("patchelf@:0.17", when="%gcc", type="build")

    depends_on("libxml2")
    depends_on("zlib-api")
    depends_on("ncurses")
    depends_on("libtool")

    variant(
        "license-agreed",
        default=False,
        sticky=True,
        description="Confirm acceptance of the EULA ({0})".format(license_url),
    )

    variant(
        "frontend",
        default="flang",
        values=("flang", "aof"),
        when="@6:",
        description=(
            "Driver set used to build applications:\n"
            "  flang: classic AOCC, clang/clang++/flang (default)\n"
            "  aof  : LLVM Flang, aoc/aoc++/aof\n"
            "Every AOCC 6 install contains both driver sets, so one install is enough.\n"
            "Installing frontend=aof separately copies the same binaries again.\n"
            "To register both frontends from one install:\n"
            "  spack install aocc@6.0.0 +license-agreed\n"
            "  spack compiler find <aocc-6.0.0-prefix>/bin\n"
            "Keep that prefix installed while the registered compilers are in use.\n"
            "With more than one aocc@6.0.0 installed, spack location -i aocc@6.0.0\n"
            "is ambiguous. Use the hash instead (spack find -l aocc, then\n"
            "spack location -i /<hash>), or put the variant before the compiler:\n"
            "aocc@6.0.0 frontend=aof %gcc.\n"
            "spack compiler info aocc shows frontend. spack compilers may not."
        ),
    )

    conflicts(
        "~license-agreed",
        msg=(
            "Installation of {0} requires acceptance of the EULA (found at {1}). Set the "
            "+license-agreed variant to confirm acceptance of the EULA"
        ).format(_name, license_url),
    )

    @run_before("install")
    def license_reminder(self):
        if self.spec.satisfies("+license-agreed"):
            tty.msg(
                "Reminder: by setting +license-agreed you are confirming you agree to the terms "
                "of the {0} EULA (found at {1})".format(self.spec.name, self.license_url)
            )
        else:
            # Conflict means we should never get here...
            msg = (
                "Installation of {0} requires acceptance of the EULA (found at {1}). Set the "
                "+license-agreed variant to confirm acceptance of the EULA"
            ).format(self.spec.name, self.license_url)
            raise InstallError(msg)

    def install(self, spec, prefix):
        print("Installing AOCC Compiler ... ")
        install_tree(".", prefix)

    def _gcc_cfg_line(self):
        """Flags for the Clang config files written into the AOCC prefix.

        AOCC 6 selects those files by driver mode: aoc reads clang.cfg, aoc++
        reads clang++.cfg, and aof reads flang.cfg. For AOCC 6 the rpath makes a
        direct link runnable without LD_LIBRARY_PATH. Compile-only invocations do
        not consume -Wl, so the unused-argument warning is suppressed. AOCC 5 and
        earlier only get --gcc-toolchain.
        """
        line = "--gcc-toolchain={0}".format(self.compiler.prefix)
        if self.spec.satisfies("@:5") or self.compiler.prefix == "/usr":
            return line
        libdir = self._libquadmath_dir()
        if not libdir:
            return line
        return "{0} -Wno-unused-command-line-argument -Wl,-rpath,{1}".format(line, libdir)

    def _patch_flang_driver_rpath(self, libdir):
        """Give flang1 and flang2 an RPATH to the GCC quadmath directory.

        AOCC 5 flang1 does not need libLLVM, so its RPATH is replaced with the
        GCC directory. AOCC 6 flang1 and flang2 also need $ORIGIN/../lib for
        libLLVM.so.21.1, so that path stays first and the GCC directory is
        appended. patchelf is invoked directly so $ORIGIN is not expanded.
        """
        binaries = [join_path(self.prefix.bin, name) for name in ("flang1", "flang2")]
        if not all(os.path.isfile(binary) for binary in binaries):
            return

        patchelf = which("patchelf", required=True)
        if self.spec.satisfies("@:5"):
            patchelf.add_default_arg("--set-rpath", libdir)
            for binary in binaries:
                patchelf(binary)
            return

        for binary in binaries:
            current = (patchelf("--print-rpath", binary, output=str) or "").strip()
            if not current:
                updated = "$ORIGIN/../lib:{0}".format(libdir)
            elif libdir in current.split(":"):
                continue
            else:
                updated = "{0}:{1}".format(current, libdir)
            patchelf("--set-rpath", updated, binary)

    @run_after("install")
    def cfg_files(self):
        if not (self.spec.satisfies("%gcc") and self.compiler.cxx is not None):
            return

        compiler_options = self._gcc_cfg_line()
        # aoc.cfg, aoc++.cfg, and aof.cfg are not read when the mode file exists.
        cfg_names = ["clang", "clang++"]
        if self.spec.satisfies("@6:"):
            cfg_names.append("flang")
        for name in cfg_names:
            with open(join_path(self.prefix.bin, "{0}.cfg".format(name)), "w") as cfg:
                cfg.write(compiler_options)

        # flang1/flang2 cannot find libquadmath of a GCC outside /usr
        libdir = None
        if self.compiler.prefix != "/usr":
            libdir = self._libquadmath_dir()
            if libdir is not None:
                self._patch_flang_driver_rpath(libdir)

        # Before 6.0 flang ignores flang.cfg, and without --gcc-toolchain it picks the
        # newest GCC it finds (e.g. a gcc-toolset), which may lack libquadmath
        if not self.spec.satisfies("@:5") or self.compiler.prefix == "/usr":
            return

        compiler_options = "--gcc-toolchain={}".format(self.compiler.prefix)
        if libdir is not None:
            compiler_options += f' -Wno-unused-command-line-argument "-Wl,-rpath,{libdir}"'
        clang = join_path(self.prefix.bin, "clang")
        flang = join_path(self.prefix.bin, "flang")
        assert os.path.islink(flang)
        os.unlink(flang)
        with open(flang, "x") as f:
            f.write(f'#!/bin/bash\nexec -a "$0" "{clang}" {compiler_options} "$@"\n')
        set_executable(flang)

    def _libquadmath_dir(self):
        for lib in ["lib64", "lib"]:
            libdir = join_path(self.compiler.prefix, lib)
            if glob.glob(join_path(libdir, "libquadmath.*")):
                return libdir
        # search gcc multiarch layout e.g. lib/gcc/x86_64-redhat-linux/13/
        gcc_lib = join_path(self.compiler.prefix, "lib", "gcc")
        if os.path.isdir(gcc_lib):
            for root, dirs, files in os.walk(gcc_lib):
                if any(f.startswith("libquadmath") for f in files):
                    return root
        return None

    _AOF_NAMES = {"c": "aoc", "cxx": "aoc++", "fortran": "aof"}
    _CLASSIC_NAMES = {"c": "clang", "cxx": "clang++", "fortran": "flang"}

    def _driver_names(self):
        if self.spec.satisfies("@6: frontend=aof"):
            return self._AOF_NAMES
        return self._CLASSIC_NAMES

    def _cc_path(self):
        return os.path.join(self.spec.prefix.bin, self._driver_names()["c"])

    def _cxx_path(self):
        return os.path.join(self.spec.prefix.bin, self._driver_names()["cxx"])

    def _fortran_path(self):
        return os.path.join(self.spec.prefix.bin, self._driver_names()["fortran"])

    @classmethod
    def runtime_constraints(cls, *, spec, pkg):
        """The aoc, aoc++ and aof link names need compiler-wrapper 1.2.0 or later."""
        if not spec.satisfies("@6: frontend=aof"):
            return
        for language in ("c", "cxx", "fortran"):
            pkg("*").depends_on(
                "compiler-wrapper@1.2:",
                when=f"%[deptypes=build virtuals={language}] aocc@{spec.versions} frontend=aof",
                type="build",
                description=f"aocc frontend=aof for {language} needs compiler-wrapper@1.2:",
            )

    @property
    def compiler_wrapper_link_paths(self):
        return {lang: os.path.join("aocc", name) for lang, name in self._driver_names().items()}

    # determine_variants splits these into one spec per frontend
    compiler_version_regex = r"AOCC_(\d+[._]\d+[._]\d+)"
    c_names = ["clang", "aoc"]
    cxx_names = ["clang++", "aoc++"]
    fortran_names = ["flang", "aof"]

    @classmethod
    def determine_variants(cls, exes, version_str):
        classic_paths = {}
        aof_paths = {}

        for exe in exes:
            bn = os.path.basename(exe)
            for lang, name in cls._CLASSIC_NAMES.items():
                if bn == name:
                    classic_paths.setdefault(lang, exe)
            for lang, name in cls._AOF_NAMES.items():
                if bn == name:
                    aof_paths.setdefault(lang, exe)

        results = []
        if Version(version_str) >= Version("6"):
            if classic_paths:
                results.append(("frontend=flang", {"compilers": classic_paths}))
            if aof_paths:
                results.append(("frontend=aof", {"compilers": aof_paths}))
        elif classic_paths:
            results.append(("", {"compilers": classic_paths}))

        if not results:
            results.append(("", {"compilers": cls.determine_compiler_paths(exes)}))

        return results

    implicit_rpath_libs = ["libclang"]

    stdcxx_libs = ("-lstdc++",)

    debug_flags = [
        "-gcodeview",
        "-gdwarf-2",
        "-gdwarf-3",
        "-gdwarf-4",
        "-gdwarf-5",
        "-gline-tables-only",
        "-gmodules",
        "-g",
    ]

    opt_flags = ["-O0", "-O1", "-O2", "-O3", "-Ofast", "-Os", "-Oz", "-Og", "-O", "-O4"]

    def _standard_flag(self, *, language: str, standard: str) -> str:
        flags = {
            "cxx": {
                "11": "-std=c++11",
                "14": "-std=c++14",
                "17": "-std=c++17",
                "20": "-std=c++20",
            },
            "c": {
                "99": "-std=c99",
                "11": "-std=c11",
                "17": "-std=c17",
            },
            "fortran": {},
        }
        # Classic flang warns and drops -std=f2018. aof accepts only that value.
        if self.spec.satisfies("@6: frontend=aof"):
            flags["fortran"]["2018"] = "-std=f2018"
        return flags[language][standard]
