# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.cmake import CMakeBuilder, CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


def _std_when(values):
    for v in values:
        if isinstance(v, str):
            yield v, ""
            continue
        for c in v:
            yield c.value, c.when


class Vecgeom(CMakePackage, CudaPackage):
    """The vectorized geometry library for particle-detector simulation
    (toolkits)."""

    homepage = "https://gitlab.cern.ch/VecGeom/VecGeom"
    url = "https://gitlab.cern.ch/VecGeom/VecGeom/-/archive/v1.1.6/VecGeom-v1.1.6.tar.gz"
    git = "https://gitlab.cern.ch/VecGeom/VecGeom.git"

    tags = ["hep"]

    maintainers("drbenmorgan", "sethrj")

    version("master", branch="master", get_full_repo=True)

    version(
        "2.3.0",
        url="https://gitlab.cern.ch/-/project/981/uploads/6838af4726a9390936902000d2a38b48/VecGeom-v2.3.0.tar.gz",
        sha256="6df051a43592ac6b50fab8aacc5a14dc8376b190877aef338ff3e46e6559d676",
    )
    version(
        "2.2.0",
        url="https://gitlab.cern.ch/-/project/981/uploads/d7c0dffe991bcd46ece918abc16045e3/VecGeom-v2.2.0.tar.gz",
        sha256="885b293a82cd3c80221e0aa2b8b5ca1b6c336abcd4b6756a2bad6e3ed4543493",
    )
    version(
        "2.1.1",
        url="https://gitlab.cern.ch/-/project/981/uploads/0a2f1154521b7dd0b9ec0ef8cd5ddece/VecGeom-v2.1.1.tar.gz",
        sha256="92fddc31987557363d7985698ec423375265aa7ee3e3dc062485611dd13eb3b8",
    )
    version(
        "2.1.0",
        url="https://gitlab.cern.ch/-/project/981/uploads/d62c7f4aa01ad0cec96ed939fd2fc4ce/VecGeom-v2.1.0.tar.gz",
        sha256="d23335472562cd97a61f21f5bde2361acda8cf50951c1b384981511ad43c99c9",
    )
    version(
        "2.0.0",
        url="https://gitlab.cern.ch/-/project/981/uploads/d2ae816669e324d5828c16857b307372/VecGeom-v2.0.0.tar.gz",
        sha256="f5fb455b2a2a5f386e171a621d0e95908ab6269803c4b186861849e8c88e8350",
    )
    version(
        "1.2.11",
        url="https://gitlab.cern.ch/-/project/981/uploads/f2a483a4a073fac560714280e0e223ec/VecGeom-v1.2.11.tar.gz",
        sha256="0e251b0c6d79401e49cd2137a32b499ce3857045683d1fc8b6cd3b527247a3ef",
        deprecated=True,
    )
    version(
        "1.2.10",
        url="https://gitlab.cern.ch/-/project/981/uploads/8e0a94013efdd1b2d4f44c3fbb10bcdf/VecGeom-v1.2.10.tar.gz",
        sha256="3e0934842694452e4cb4a265428cb99af1ecc45f0e2d28a32dfeaa0634c21e2a",
        deprecated=True,
    )
    version(
        "1.1.20",
        sha256="e1c75e480fc72bca8f8072ea00320878a9ae375eed7401628b15cddd097ed7fd",
        deprecated=True,
    )

    _cxxstd_values = (
        conditional("11", "14", when="@:1.1"),
        "17",
        conditional("20", when="@1.2:"),
        # Assuming versions not supporting C++20 do not support C++23
        conditional("23", when="@1.2:"),
    )
    variant(
        "cxxstd",
        default="20",
        values=_cxxstd_values,
        multi=False,
        description="Use the specified C++ standard when building",
    )
    variant("gdml", default=True, description="Support native GDML geometry descriptions")
    variant("shared", default=True, description="Build shared libraries")
    variant(
        "surface", default=False, when="@2:", description="Support surface frame representation"
    )
    variant(
        "nav",
        default="index",
        values=(
            "index",
            conditional("tuple", when="@2:"),
            conditional("path", when="@:2.0 ~cuda"),
        ),
        description="Navigation state implementation",
    )
    variant(
        "maxdepth",
        default="4",
        values=("2", "4", "8"),
        when="nav=tuple",
        description="Tuple state size",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("googletest", type="test", when="@2.1:")

    depends_on("veccore@0.8.1:", when="@:2.2")

    conflicts("+cuda", when="@:1.1.5")

    # HIP support was added in 2.3 (upstream commit 1fb5bd65). The variants are
    # declared here rather than by inheriting ROCmPackage, which defines them
    # unconditionally.
    variant("rocm", default=False, description="Enable ROCm support", when="@2.3:")
    variant(
        "amdgpu_target",
        description="AMD GPU architecture",
        values=any_combination_of(*ROCmPackage.amdgpu_targets),
        sticky=True,
        when="+rocm",
    )
    conflicts("amdgpu_target=none", when="+rocm")
    conflicts("+rocm", when="+cuda", msg="AMD and NVIDIA accelerators are incompatible")
    with when("+rocm"):
        # The device link is performed by the C++ compiler driver, which must be ROCm's clang++
        requires("%cxx=llvm-amdgpu", msg="vecgeom+rocm requires llvm-amdgpu as the C++ compiler")
        depends_on("hip +rocm @7.0:")
        # CudaRdcUtils needs CMake 3.24; ROCm 7.0 is the oldest tested release
        depends_on("cmake@3.24:", type="build")

    # Fix empty -Xcompiler= with nvcc
    patch(
        "https://gitlab.cern.ch/VecGeom/VecGeom/-/commit/0bf9b675ab70eb5cb9409ff73c1152fd1326dbf4.diff",
        sha256="f172b0a9ee1de4931b106d8500d1a60d5688c9bce324cf12ca107ec866a16c56",
        when="@1.2.7:1.2.10 +cuda ^cuda@:11",
    )
    # Fix -Wmissing-template-arg-list-after-template-kw
    patch(
        "https://gitlab.cern.ch/VecGeom/VecGeom/-/merge_requests/1251.diff",
        sha256="b9419c6666389b69ee2c9125d10f25b423fce339495413ac4762ae6f32bdea63",
        when="@:1.2.10 ^apple-clang@17:",
    )

    for _std, _when in _std_when(_cxxstd_values):
        depends_on(f"xerces-c cxxstd={_std}", when=f"{_when} +gdml cxxstd={_std}")

    def cmake_args(self):
        spec = self.spec
        define = self.define
        from_variant = self.define_from_variant

        target_instructions = "empty"
        if "~cuda" in spec:
            # Only add vectorization if CUDA is disabled due to nvcc flag
            # forwarding issues
            vecgeom_arch = "sse2 sse3 ssse3 sse4.1 sse4.2 avx avx2".split()
            for feature in reversed(vecgeom_arch):
                if feature.replace(".", "_") in spec.target:
                    target_instructions = feature
                    break

        prefix = "VECGEOM_" if spec.satisfies("@1.2:") else ""
        args = [
            define(prefix + "NO_SPECIALIZATION", True),
            define("VECGEOM_VECTOR", target_instructions),
            from_variant("BUILD_SHARED_LIBS", "shared"),
            from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            from_variant(prefix + "GDML", "gdml"),
            define(prefix + "GEANT4", False),
            define(prefix + "ROOT", False),
            from_variant("VECGEOM_USE_SURF", "surface"),
        ]

        if spec.satisfies("@2.3:"):
            device_backend = "OFF"
            if "+cuda" in spec:
                device_backend = "CUDA"
            elif "+rocm" in spec:
                device_backend = "HIP"
            args.append(define("VECGEOM_DEVICE_BACKEND", device_backend))
        else:
            # Deprecated and ignored in v2.3
            args.extend(
                [
                    define(prefix + "BUILTIN_VECCORE", False),
                    define(prefix + "BACKEND", "Scalar"),
                ]
            )
            args.append(from_variant("VECGEOM_ENABLE_CUDA", "cuda"))

        if "+cuda" in spec:
            # This will add an (ignored) empty string if no values are
            # selected, otherwise will add a CMake list of arch values
            args.append(define("CMAKE_CUDA_ARCHITECTURES", spec.variants["cuda_arch"].value))

        if "+rocm" in spec:
            args.append(CMakeBuilder.define_hip_architectures(self))

        # Set nav flags
        if spec.satisfies("@2:"):
            args.extend(
                [
                    from_variant(prefix + "NAV", "nav"),
                    define("VECGEOM_SINGLE_PRECISION", False),
                    define("VECGEOM_BVH_SINGLE", False),
                    define("VECGEOM_NAVTABLE_RECOMMEND", False),
                ]
            )
            if spec.satisfies("nav=tuple"):
                args.append(define("VECGEOM_NAVTUPLE_MAXDEPTH", spec.variants["maxdepth"].value))
        else:
            args.append(define(prefix + "NAVINDEX", spec.satisfies("nav=index")))

        # Set testing flags
        build_tests = self.run_tests
        args.append(define("BUILD_TESTING", build_tests))
        if spec.satisfies("@:1.1"):
            args.extend(
                [
                    define("CTEST", build_tests),
                    define("GDMLTESTING", build_tests and "+gdml" in spec),
                ]
            )

        # When building with C++20 and Ninja, clang installations that
        # lack clang-scan-deps (e.g., vanilla Ubuntu 24's clang-18) fail with
        # CMAKE_CXX_COMPILER_CLANG_SCAN_DEPS-NOTFOUND errors.
        # VecGeom doesn't currently use C++20 modules, so we just disable
        # this capability.
        args.append(define("CMAKE_CXX_SCAN_FOR_MODULES", False))

        return args
