# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import glob
import hashlib
import os

from spack.package import *


class Ftlc(Package):
    """Faster Than Light Compiler (FTLC) is a fast C23 and C++23
    compiler with its own runtime and library, generating native
    machine code with whole-program optimization."""

    homepage = "https://rysana.com/ftlc"
    url = "https://github.com/rysana-os/ftlc/archive/refs/tags/0.4.25.tar.gz"
    git = "https://github.com/rysana-os/ftlc.git"

    license("MIT AND (Apache-2.0 WITH LLVM-exception)")

    version("0.4.25", sha256="b1d0110cf153bf208a4c765df5a8afde210cadff5aebffedf4e4a8e40d6f76aa")

    depends_on("cxx", type="build")
    depends_on("diffutils", type="build")
    requires("%cxx=gcc@15.2:", msg="FTLC bootstrap requires GCC 15.2 or newer")

    # FTLC requires AVX2 and BMI2 on x86-64.
    # Minimum supported CPUs: Intel Haswell and AMD Excavator.
    # See upstream docs/install.md.
    # Use x86-64-v3 as a conservative architectural baseline.
    # Reject unsupported targets before starting the bootstrap.
    requires(
        "target=x86_64_v3: platform=linux",
        msg="FTLC requires Linux and an x86-64-v3 CPU "
        "(AVX2, BMI2; Intel Haswell, AMD Excavator, or newer). "
        "See https://github.com/rysana-os/ftlc/blob/0.4.25/docs/install.md",
    )

    def patch(self):
        # Not defined by kernel headers before 5.3
        filter_file("SYS_pidfd_open", "434", "src/driver/cache.cpp", string=True)

    phases = [
        "bootstrap_stage0",
        "bootstrap_stage1",
        "train",
        "bootstrap_stage2",
        "bootstrap_stage3",
        "install",
    ]

    def bootstrap_stage0(self, spec, prefix):
        cxx = Executable(self.compiler.cxx)

        mkdirp("build/gen")

        cxx("-std=c++23", "-O3", "src/tools/mkembed.cpp", "-o", "build/mkembed")

        Executable("./build/mkembed")("src", "build/gen")

        cxx(
            "-std=c++23",
            "-pthread",
            "-O3",
            "-Isrc",
            "-Ibuild/gen",
            "src/tools/mkimage.cpp",
            "-o",
            "build/mkimage",
        )

        Executable("./build/mkimage")("build/gen/libimage.bin", "build/gen/libimage_embed.cpp")

        cxx(
            "-std=c++23",
            "-pthread",
            "-O0",
            "-w",
            "-Isrc",
            "-Ibuild/gen",
            "src/unity.cpp",
            "-o",
            "build/stage0",
        )

    def bootstrap_stage1(self, spec, prefix):
        compiler = Executable("./build/stage0")

        flags = ["-std=c++23", "-O3", "-Wall", "-Wextra", "-Wno-unused-parameter"]

        mkdirp("build/gen")

        compiler("-std=c++23", "-O3", "src/tools/mkembed.cpp", "-o", "build/mkembed")

        Executable("./build/mkembed")("src", "build/gen")

        compiler(
            "-std=c++23",
            "-O3",
            "-Isrc",
            "-Ibuild/gen",
            "src/tools/mkimage.cpp",
            "-o",
            "build/mkimage",
        )

        Executable("./build/mkimage")("build/gen/libimage.bin", "build/gen/libimage_embed.cpp")

        compiler(*flags, "-Isrc", "-Ibuild/gen", "src/unity.cpp", "-static", "-o", "build/stage1")

    def train(self, spec, prefix):
        top = os.getcwd()
        compiler = Executable(join_path(top, "build", "stage1"))

        mkdirp("build/rtmemo")

        sources = sorted(glob.glob("src/tools/train/*.c"))
        sources += sorted(glob.glob("src/tools/train/*.cpp"))

        n = 0

        for source in sources:
            for optimization in ("-O0", "-O3"):
                n += 1
                record = join_path(top, "build", "rtmemo", str(n))

                mkdirp(record)

                print(f"Training {n:3d}: {optimization} {source}")

                with working_dir("build/rtmemo"):
                    compiler(
                        optimization,
                        join_path(top, source),
                        "-o",
                        os.devnull,
                        extra_env={
                            "FTLC_RTMEMO_RECORD": record,
                            "FTLC_NOCACHE": "1",
                        },
                    )

        Executable("./build/mkembed")("--rtmemo", "build/rtmemo", "build/gen")

        print(f"Training compilations: {n}")

    def bootstrap_stage2(self, spec, prefix):
        compiler = Executable("./build/stage1")

        flags = ["-std=c++23", "-O3", "-Wall", "-Wextra", "-Wno-unused-parameter"]

        with open("build/gen/rtmemo.inc", "rb") as stream:
            digest = hashlib.sha256(stream.read()).hexdigest()

        memo = "-DFTLC_RTMEMO_IMAGE=" + digest

        print(f"Runtime cache SHA-256: {digest}")

        compiler(
            *flags, memo, "-Isrc", "-Ibuild/gen", "src/unity.cpp", "-static", "-o", "build/stage2"
        )

    def bootstrap_stage3(self, spec, prefix):
        compiler = Executable("./build/stage2")

        flags = ["-std=c++23", "-O3", "-Wall", "-Wextra", "-Wno-unused-parameter"]

        with open("build/gen/rtmemo.inc", "rb") as stream:
            digest = hashlib.sha256(stream.read()).hexdigest()

        memo = "-DFTLC_RTMEMO_IMAGE=" + digest

        compiler(
            *flags, memo, "-Isrc", "-Ibuild/gen", "src/unity.cpp", "-static", "-o", "build/stage3"
        )

        Executable("cmp")("build/stage2", "build/stage3")

        print("Verified binary fixed point: stage2 == stage3")

    def install(self, spec, prefix):
        mkdirp(prefix.bin)
        install("build/stage2", join_path(prefix.bin, "ftlc"))
