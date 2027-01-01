# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import glob
import os
import subprocess
import sys
import tempfile

from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.generic import Package
from spack_repo.builtin.build_systems.python import PythonExtension, PythonPipBuilder
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *

rocm_dependencies = [
    "rocrand",
    "rocblas",
    "rocfft",
    "hipfft",
    "rccl",
    "hipsparse",
    "rocprim",
    "hipsolver",
    "hiprand",
    "rocsolver",
    "hipsolver",
    "hipblas",
    "hipcub",
    "miopen-hip",
]


class PyTensorflow(Package, CudaPackage, ROCmPackage, PythonExtension):
    """TensorFlow is an open source machine learning framework for everyone."""

    homepage = "https://www.tensorflow.org"
    url = "https://github.com/tensorflow/tensorflow/archive/v2.3.1.tar.gz"
    git = "https://github.com/tensorflow/tensorflow.git"
    import_modules = ["tensorflow"]

    license("Apache-2.0")
    maintainers("adamjstewart", "aweits", "afzpatel")
    tags = ["e4s"]

    version(
        "2.22.0-rocm-enhanced",
        git="https://github.com/ROCm/tensorflow-upstream.git",
        branch="r2.22-rocm-enhanced",
        commit="2f92135d10db4fcac0d372279ba2a96ee1dfd8f1",
    )
    version("2.22.0", sha256="9e46fa040ad7f960555679515b189ba2b342fd4c96517c952eee490b0eb52a91")
    version(
        "2.21.0-rocm-enhanced",
        git="https://github.com/ROCm/tensorflow-upstream.git",
        branch="r2.21-rocm-enhanced",
        commit="a0926cc4477566dc609ca341f5275ac9c4005f86",
    )
    version("2.21.0", sha256="ef3568bb4865d6c1b2564fb5689c19b6b9a5311572cd1f2ff9198636a8520921")
    version(
        "2.20.0-rocm-enhanced",
        sha256="1db75eb24f617ac0b1aea417c294cbdf98ec7ede3cb2957e07c1e9f8eefa8713",
        url="https://github.com/ROCm/tensorflow-upstream/archive/refs/tags/v2.20.0-rocm-enhanced.tar.gz",
    )
    version("2.20.0", sha256="a640d1f97be316a09301dfc9347e3d929ad4d9a2336e3ca23c32c93b0ff7e5d0")
    version("2.19.1", sha256="fcfb3e88ab3eebdbab98a03c869a4d2616d52ea166c8d8021de1ef921b47be8d")
    version("2.19.0", sha256="4691b18e8c914cdf6759b80f1b3b7f3e17be41099607ed0143134f38836d058e")
    version("2.18.1", sha256="467c512b631e72ad5c9d5c16b23669bcf89675de630cfbb58f9dde746d34afa8")
    with default_args(deprecated=True):
        # https://www.cvedetails.com/cve/CVE-2025-55559/
        # https://www.cvedetails.com/cve/CVE-2025-55556/
        version(
            "2.18.0-rocm-enhanced",
            sha256="85f44bed166927b2e22db28f5c4e4538da22221fedd9c2f47c763c52a0e40814",
            url="https://github.com/ROCm/tensorflow-upstream/archive/refs/tags/v2.18.0-rocm-enhanced.tar.gz",
        )
        version(
            "2.18.0", sha256="d7876f4bb0235cac60eb6316392a7c48676729860da1ab659fb440379ad5186d"
        )
    version("2.17.1", sha256="2d3cfb48510f92f3a52fb05b820481c6f066a342a9f5296fe26d72c4ea757700")
    version("2.17.0", sha256="9cc4d5773b8ee910079baaecb4086d0c28939f024dd74b33fc5e64779b6533dc")
    version("2.16.2", sha256="023849bf253080cb1e4f09386f5eb900492da2288274086ed6cfecd6d99da9eb")
    version("2.16.1", sha256="c729e56efc945c6df08efe5c9f5b8b89329c7c91b8f40ad2bb3e13900bd4876d")
    version(
        "2.16.1-rocm-enhanced",
        sha256="e1b63b1b5d5b014194ed33113c7fa7f26ecb8d36333282b8c550e795e0eb31c6",
        url="https://github.com/ROCm/tensorflow-upstream/archive/refs/tags/v2.16.1-rocm-enhanced.tar.gz",
    )
    version("2.15.1", sha256="f36416d831f06fe866e149c7cd752da410a11178b01ff5620e9f265511ed57cf")
    version("2.15.0", sha256="9cec5acb0ecf2d47b16891f8bc5bc6fbfdffe1700bdadc0d9ebe27ea34f0c220")
    version("2.14.1", sha256="6b31ed347ed7a03c45b906aa41628ac91c3db7c84cb816971400d470e58ba494")
    version(
        "2.14-rocm-enhanced",
        git="https://github.com/ROCm/tensorflow-upstream.git",
        branch="r2.14-rocm-enhanced-nohipblaslt-build",
    )
    version("2.14.0", sha256="ce357fd0728f0d1b0831d1653f475591662ec5bca736a94ff789e6b1944df19f")
    version("2.13.1", sha256="89c07aebd4f41fbe0d08cc88aef00305542134f2f16d3b62918dc3c1182f33e2")
    version("2.13.0", sha256="e58c939079588623e6fa1d054aec2f90f95018266e0a970fd353a5244f5173dc")
    with default_args(deprecated=True):
        # https://www.cvedetails.com/cve/CVE-2024-3660/
        # https://www.cvedetails.com/cve/CVE-2023-33976/
        version(
            "2.12.1", sha256="6bc4600cc0b88e9e40f1800096f5bddbbd3b6e5527a030dea631b87f2ae46b5b"
        )
        version(
            "2.12.0", sha256="c030cb1905bff1d2446615992aad8d8d85cbe90c4fb625cee458c63bf466bc8e"
        )
        version(
            "2.11.1", sha256="624ed1cc170cdcc19e8a15d8cdde989a9a1c6b0534c90b38a6b2f06fb2963e5f"
        )
        # https://www.cvedetails.com/cve/CVE-2023-27579/
        # https://www.cvedetails.com/cve/CVE-2023-25801/
        # https://www.cvedetails.com/cve/CVE-2023-25676/
        # https://www.cvedetails.com/cve/CVE-2023-25675/
        # https://www.cvedetails.com/cve/CVE-2023-25674/
        # https://www.cvedetails.com/cve/CVE-2023-25673/
        # https://www.cvedetails.com/cve/CVE-2023-25672/
        # https://www.cvedetails.com/cve/CVE-2023-25671/
        # and many, many more...
        version(
            "2.11.0-rocm-enhanced",
            sha256="0c4ee8d83bc72215cbc1a5cd3e88cde1a9cf7304237d3e3d8d105ff09827d903",
            url="https://github.com/ROCmSoftwarePlatform/tensorflow-upstream/archive/refs/tags/v2.11.0-rocm-enhanced.tar.gz",
        )
        version(
            "2.11.0", sha256="99c732b92b1b37fc243a559e02f9aef5671771e272758aa4aec7f34dc92dac48"
        )
        version(
            "2.10.1", sha256="622a92e22e6f3f4300ea43b3025a0b6122f1cc0e2d9233235e4c628c331a94a3"
        )
        version(
            "2.10.0", sha256="b5a1bb04c84b6fe1538377e5a1f649bb5d5f0b2e3625a3c526ff3a8af88633e8"
        )
        version("2.9.3", sha256="59d09bd00eef6f07477eea2f50778582edd4b7b2850a396f1fd0c646b357a573")
        version("2.9.2", sha256="8cd7ed82b096dc349764c3369331751e870d39c86e73bbb5374e1664a59dcdf7")
        version("2.9.1", sha256="6eaf86ead73e23988fe192da1db68f4d3828bcdd0f3a9dc195935e339c95dbdc")
        version("2.9.0", sha256="8087cb0c529f04a4bfe480e49925cd64a904ad16d8ec66b98e2aacdfd53c80ff")
        version("2.8.4", sha256="c08a222792bdbff9da299c7885561ee27b95d414d1111c426efac4ccdce92cde")
        version("2.8.3", sha256="4b7ecbe50b36887e1615bc2a582cb86df1250004d8bb540e18336d539803b5a7")
        version("2.8.2", sha256="b3f860c02c22a30e9787e2548ca252ab289a76b7778af6e9fa763d4aafd904c7")
        version("2.8.1", sha256="4b487a63d6f0c1ca46a2ac37ba4687eabdc3a260c222616fa414f6df73228cec")
        version("2.8.0", sha256="66b953ae7fba61fd78969a2e24e350b26ec116cf2e6a7eb93d02c63939c6f9f7")
        version(
            "2.7.4-rocm-enhanced",
            sha256="45b79c125edfdc008274f1b150d8b5a53b3ff4713fd1ad1ff4738f515aad8191",
            url="https://github.com/ROCmSoftwarePlatform/tensorflow-upstream/archive/refs/tags/v2.7.4-rocm-enhanced.tar.gz",
        )
        version("2.7.4", sha256="75b2e40a9623df32da16d8e97528f5e02e4a958e23b1f2ee9637be8eec5d021b")
        version("2.7.3", sha256="b576c2e124cd6d4d04cbfe985430a0d955614e882172b2258217f0ec9b61f39b")
        version("2.7.2", sha256="b3c8577f3b7cc82368ff7f9315821d506abd2f716ea6692977d255b7d8bc54c0")
        version("2.7.1", sha256="abebe2cf5ca379e18071693ca5f45b88ade941b16258a21cc1f12d77d5387a21")
        version("2.7.0", sha256="bb124905c7fdacd81e7c842b287c169bbf377d29c74c9dacc04f96c9793747bb")
        version("2.6.5", sha256="305da42845ac584a42494e521c92a88ce92ee47d93022d4c0bb45180b5c19a8c")
        version("2.6.4", sha256="6a9e54f46039ef0a6f0a1adf19befa510044d3203d1e124dba8318ec4b1e0210")
        version("2.6.3", sha256="7a71dde0987677b9512b202eb6ae119e0e308b1ea15b66dcfce001a44873997b")
        version("2.6.2", sha256="e68c1d346fc3d529653530ca346b2c62f5b31bd4fcca7ffc9c65bb39ab2f6ed3")
        version("2.6.1", sha256="8e457f617bc2eb43de2a51900e7922b60a8107e2524b2576438f1acccee1d043")
        version("2.6.0", sha256="41b32eeaddcbc02b0583660bcf508469550e4cd0f86b22d2abe72dfebeacde0f")
        version("2.5.3", sha256="58d69b7163f7624debc243750976d27fa7dddbc6fb7c5215aec94732bcc670e1")
        version("2.5.2", sha256="bcccc6ba0b8ac1d10d3302f766eed71911acecc0bc43d0bd27d97a1e7ce275a8")
        version("2.5.1", sha256="8d2728e155a3aa6befd9cb3d0980fabd25e2142d124f8f6b6c78cdf17ff79da5")
        version("2.5.0", sha256="233875ea27fc357f6b714b2a0de5f6ff124b50c1ee9b3b41f9e726e9e677b86c")

    variant("mkl", default=False, description="Build with MKL support")
    variant("jemalloc", default=False, description="Build with jemalloc as malloc support")
    variant("gcp", default=False, description="Build with Google Cloud Platform support")
    variant(
        "hdfs", default=False, when="@:2.17", description="Build with Hadoop File System support"
    )
    variant(
        "aws", default=False, when="@:2.17", description="Build with Amazon AWS Platform support"
    )
    variant("xla", default=sys.platform != "darwin", description="Build with XLA JIT support")
    variant("gdr", default=False, description="Build with GDR support")
    variant("verbs", default=False, description="Build with libverbs support")
    variant("ngraph", default=False, description="Build with Intel nGraph support")
    variant("opencl", default=False, description="Build with OpenCL SYCL support")
    variant("computecpp", default=False, description="Build with ComputeCPP support")
    variant(
        "tensorrt", default=False, description="Build with TensorRT support"
    )  # TODO: enable when TensorRT in Spack
    variant("cuda", default=sys.platform != "darwin", description="Build with CUDA support")
    variant(
        "nccl", default=sys.platform.startswith("linux"), description="Enable NVIDIA NCCL support"
    )
    variant("mpi", default=False, description="Build with MPI support")
    variant("android", default=False, description="Configure for Android builds")
    variant("ios", default=False, description="Build with iOS support (macOS only)")
    variant("monolithic", default=False, description="Static monolithic build")
    variant("numa", default=False, description="Build with NUMA support")
    variant(
        "dynamic_kernels",
        default=sys.platform.startswith("linux"),
        description="Build kernels into separate shared objects",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    extends("python")

    with default_args(type="build"):
        # Bazel tends to be backwards-compatible within major versions
        # See .bazelversion
        depends_on("bazel@7.7.0:7", when="@2.21:")
        depends_on("bazel@7.4.1:7", when="@2.20")
        depends_on("bazel@6.5.0:6", when="@2.16:2.19")
        depends_on("bazel@6.1.0:6", when="@2.14:2.15")
        depends_on("bazel@5.3.0:5", when="@2.11:2.13")
        depends_on("bazel@5.1.1:5", when="@2.10")
        # See _TF_MIN_BAZEL_VERSION and _TF_MAX_BAZEL_VERSION in configure.py
        depends_on("bazel@4.2.2:5", when="@2.9")
        depends_on("bazel@4.2.1:4", when="@2.8")
        depends_on("bazel@3.7.2:4", when="@2.7")
        depends_on("bazel@3.7.2:3", when="@2.5:2.6")

        # tensorflow/tools/pip_package/build_pip_package.sh
        depends_on("patchelf", when="@2.13: platform=linux")
        # tensorflow/lite/acceleration/configuration/BUILD
        depends_on("perl", when="@2.13:")
        # https://github.com/tensorflow/tensorflow/issues/60179#issuecomment-1491238631
        depends_on("coreutils", when="@2.13: platform=darwin")
        # XLA requires xxd now
        depends_on("xxd-standalone", when="@2.21:")

        depends_on("swig")
        depends_on("py-pip")
        depends_on("py-wheel")

    with default_args(type=("build", "run")):
        # Python support based on wheel availability
        depends_on("python@3.10:3.14", when="@2.22:")
        depends_on("python@3.10:3.13", when="@2.21")
        depends_on("python@3.9:3.13", when="@2.20")
        depends_on("python@3.9:3.12", when="@2.16:2.19")
        depends_on("python@3.9:3.11", when="@2.14:2.15")
        depends_on("python@3.8:3.11", when="@2.12:2.13")
        depends_on("python@:3.10", when="@2.8:2.11")
        depends_on("python@:3.9", when="@:2.7")

        # Listed under REQUIRED_PACKAGES in tensorflow/tools/pip_package/setup.py.tpl
        depends_on("py-absl-py@1:", when="@2.9:")
        depends_on("py-absl-py@0.4:", when="@2.7:2.8")
        depends_on("py-absl-py@0.10:0", when="@2.4:2.6")
        depends_on("py-astunparse@1.6:", when="@2.7:")
        depends_on("py-astunparse@1.6.3:1.6", when="@2.4:2.6")
        depends_on("py-flatbuffers@25.9.23:", when="@2.21:")
        depends_on("py-flatbuffers@24.3.25:", when="@2.17:")
        depends_on("py-flatbuffers@23.5.26:", when="@2.14:")
        depends_on("py-flatbuffers@23.1.21:", when="@2.13")
        depends_on("py-flatbuffers@2:", when="@2.10:2.12")
        depends_on("py-flatbuffers@1.12:1", when="@2.9")
        depends_on("py-flatbuffers@1.12:", when="@2.8")
        depends_on("py-flatbuffers@1.12:2", when="@2.7")
        depends_on("py-flatbuffers@1.12", when="@2.4:2.6")
        depends_on("py-gast@0.2.1:0.4,0.5.3:", when="@2.14:")
        depends_on("py-gast@0.2.1:0.4.0", when="@2.9:2.13")
        depends_on("py-gast@0.2.1:", when="@2.8")
        depends_on("py-gast@0.2.1:0.4", when="@2.7")
        depends_on("py-gast@0.4.0", when="@2.5:2.6")
        depends_on("py-google-pasta@0.1.1:", when="@2.7:")
        depends_on("py-google-pasta@0.2:0", when="@2.4:2.6")
        depends_on("py-libclang@13:", when="@2.9:")
        depends_on("py-libclang@9.0.1:", when="@2.7:2.8")
        depends_on("py-opt-einsum@2.3.2:", when="@2.7:")
        depends_on("py-opt-einsum@3.3", when="@2.4:2.6")
        depends_on("py-packaging", when="@2.9:")
        depends_on("py-protobuf@6.31.1:7", when="@2.21:")
        depends_on("py-protobuf@5.28:7", when="@2.20")
        depends_on("py-protobuf@3.20.3:4.20,4.21.6:5", when="@2.18:2.19")
        depends_on("py-protobuf@3.20.3:4.20,4.21.6:4", when="@2.12:2.17")
        # https://github.com/protocolbuffers/protobuf/issues/10051
        # https://github.com/tensorflow/tensorflow/issues/56266
        depends_on("py-protobuf@3.9.2:3.19", when="@:2.11")
        depends_on("py-requests@2.21:2", when="@2.16:")
        depends_on("py-requests")
        depends_on("py-setuptools")
        depends_on("py-six@1.12:", when="@2.7:")
        depends_on("py-six@1.15", when="@2.4:2.6")
        depends_on("py-termcolor@1.1:", when="@2.7:")
        depends_on("py-termcolor@1.1", when="@2.4:2.6")
        depends_on("py-typing-extensions@3.6.6:", when="@2.7:2.12,2.14:")
        depends_on("py-typing-extensions@3.6.6:4.5", when="@2.13")
        depends_on("py-typing-extensions@3.7.4:3.7", when="@2.4:2.6")
        depends_on("py-wrapt@1.11:", when="@2.7:2.11,2.13,2.16:")
        depends_on("py-wrapt@1.11:1.14", when="@2.12,2.14:2.15")
        depends_on("py-wrapt@1.12.1:1.12", when="@2.4:2.6")

        if sys.byteorder == "little":
            # Only builds correctly on little-endian machines
            depends_on("py-grpcio@1.24.3:1", when="@2.7:")
            depends_on("py-grpcio@1.37.0:1", when="@2.6")
            depends_on("py-grpcio@1.34", when="@2.5")

        # TODO: support circular run-time dependencies
        # depends_on('py-keras')

        depends_on("py-numpy@1.26:", when="@2.20:")
        depends_on("py-numpy@1.26:2.1", when="@2.19")
        depends_on("py-numpy@1.26:2.0", when="@2.18")
        depends_on("py-numpy@1.23.5:", when="@2.14:2.17")
        depends_on("py-numpy@1.22:1.24.3", when="@2.13")
        depends_on("py-numpy@1.22:1.23", when="@2.12")
        depends_on("py-numpy@1.20:", when="@2.8:2.11")
        depends_on("py-numpy@1.14.5:", when="@2.7")
        depends_on("py-numpy@1.19.2:1.19", when="@2.4:2.6")
        # https://github.com/tensorflow/tensorflow/issues/67291
        depends_on("py-numpy@:1", when="@:2.17")
        depends_on("py-h5py@3.11:", when="@2.18:")
        depends_on("py-h5py@3.10:", when="@2.16:")
        depends_on("py-h5py@2.9:", when="@2.7:2.15")
        depends_on("py-h5py@3.1", when="@2.5:2.6")
        # propagate the mpi variant setting for h5py/hdf5 to avoid unexpected crashes
        depends_on("py-h5py+mpi", when="+mpi")
        depends_on("py-h5py~mpi", when="~mpi")
        depends_on("hdf5+mpi", when="+mpi")
        depends_on("hdf5~mpi", when="~mpi")
        depends_on("py-ml-dtypes@0.5.1:0", when="@2.19:")
        depends_on("py-ml-dtypes@0.4:0", when="@2.18.1")
        depends_on("py-ml-dtypes@0.4", when="@2.18.0")
        depends_on("py-ml-dtypes@0.3.1:0.4", when="@2.17")
        depends_on("py-ml-dtypes@0.3.1:0.3", when="@2.15.1:2.16")
        depends_on("py-ml-dtypes@0.2", when="@2.15.0")
        depends_on("py-ml-dtypes@0.2.0", when="@2.14")

        # Historical dependencies
        depends_on("py-jax@0.3.15:", when="@2.12")
        depends_on("py-keras-preprocessing@1.1.1:", when="@2.7:2.10")
        depends_on("py-keras-preprocessing@1.1.2:1.1", when="@2.4:2.6")
        depends_on("py-wheel@0.32:0", when="@2.7")
        depends_on("py-wheel@0.35:0", when="@2.4:2.6")

        for minor_ver in range(5, 21):
            depends_on("py-tensorboard@2.{}".format(minor_ver), when="@2.{}".format(minor_ver))

        # TODO: add packages for these dependencies
        # depends_on("py-tensorflow-io-gcs-filesystem@0.23.1:", when="@2.8:2.19")
        # depends_on("py-tensorflow-io-gcs-filesystem@0.21:", when="@2.7")

    # TODO: add packages for some of these dependencies
    depends_on("mkl", when="+mkl")
    depends_on("curl", when="+gcp")
    # depends_on('computecpp', when='+opencl+computecpp')
    # depends_on('trisycl',    when='+opencl~computepp')
    with when("+cuda"):
        # https://www.tensorflow.org/install/source#gpu
        depends_on("cuda@12.5:", when="@2.18:")
        depends_on("cuda@12.3:", when="@2.16:")
        depends_on("cuda@12.2:", when="@2.15:")
        depends_on("cuda@11.8:", when="@2.12:")
        depends_on("cuda@11.2:", when="@2.5:")

        depends_on("cuda@:11.7.0", when="@:2.9")
        depends_on("cuda@:11.4", when="@2.4:2.7")

        depends_on("cudnn@9.3:", when="@2.18:")
        depends_on("cudnn@:8", when="@:2.17")
        depends_on("cudnn@8.9:", when="@2.15:")
        depends_on("cudnn@8.7:", when="@2.14:")
        depends_on("cudnn@8.6:", when="@2.12:")
        depends_on("cudnn@8.1:", when="@2.5:")

    # depends_on('tensorrt', when='+tensorrt')
    depends_on("nccl", when="+nccl+cuda")
    depends_on("mpi", when="+mpi")
    # depends_on('android-ndk@10:18', when='+android')
    # depends_on('android-sdk', when='+android')

    with when("+rocm"):
        depends_on("llvm-amdgpu")
        depends_on("roctracer-dev", when="@:2.20")
        depends_on("hipblaslt", when="@2.20:")
        depends_on("rocsparse", when="@2.21:")
        depends_on("rocprofiler-sdk", when="@2.21:")
        depends_on("amdsmi", when="@2.22:")
        for pkg_dep in rocm_dependencies:
            depends_on(f"{pkg_dep}@6.0:", when="@2.14:")
            depends_on(f"{pkg_dep}@:6.3", when="@:2.18")
            depends_on(pkg_dep)

    # Check configure and configure.py to see when these variants are supported
    conflicts("+mkl", when="platform=darwin", msg="Darwin is not yet supported")
    conflicts(
        "+jemalloc",
        when="platform=darwin",
        msg="Currently jemalloc is only support on Linux platform",
    )
    conflicts("+opencl", when="platform=windows")
    conflicts("+computecpp", when="~opencl")
    conflicts(
        "+cuda",
        when="+rocm",
        msg="CUDA / ROCm are mututally exclusive. At most 1 GPU platform can be configured",
    )
    conflicts("+cuda", when="platform=darwin", msg="There is no GPU support for macOS")
    conflicts(
        "cuda_arch=none",
        when="+cuda",
        msg="Must specify CUDA compute capabilities of your GPU, see https://developer.nvidia.com/cuda-gpus",
    )
    conflicts("cuda_arch=20", msg="TensorFlow only supports compute capabilities >= 3.5")
    conflicts("cuda_arch=30", msg="TensorFlow only supports compute capabilities >= 3.5")
    conflicts("cuda_arch=32", msg="TensorFlow only supports compute capabilities >= 3.5")
    conflicts("+tensorrt", when="~cuda")
    conflicts(
        "+tensorrt",
        when="platform=darwin",
        msg="Currently TensorRT is only supported on Linux platform",
    )
    conflicts("+nccl", when="~cuda~rocm")
    conflicts(
        "+nccl", when="platform=darwin", msg="Currently NCCL is only supported on Linux platform"
    )
    conflicts("+mpi", when="platform=windows")
    conflicts("+ios", when="platform=linux", msg="iOS support only available on macOS")

    rocm_versions = [
        "2.7.4-rocm-enhanced",
        "2.11.0-rocm-enhanced",
        "2.14-rocm-enhanced",
        "2.16.1-rocm-enhanced",
        "2.18.0-rocm-enhanced",
        "2.20.0-rocm-enhanced",
        "2.21.0-rocm-enhanced",
        "2.22.0-rocm-enhanced",
    ]
    rocm_conflicts = [
        ":2.7.4-a",
        "2.7.4.0:2.11.0-a",
        "2.11.0.0:2.14-a",
        "2.14-z:2.16.1-a",
        "2.16.1-z:2.18.0-a",
        "2.18.0-z:2.20.0-a",
        "2.20.0-z:2.21.0-a",
        "2.21.0-z:2.22.0-a",
        "2.22.0-z:",
    ]

    conflicts("~rocm", when=f"@{','.join(rocm_versions)}")
    conflicts("+rocm", when=f"@{','.join(rocm_conflicts)}")

    # wheel 0.40 upgrades vendored packaging, trips over tensorflow-io-gcs-filesystem identifier
    conflicts("%py-wheel@0.40:", when="@2.11:2.13")

    # https://www.tensorflow.org/install/source#tested_build_configurations
    # https://github.com/tensorflow/tensorflow/issues/70199
    # (-mavx512fp16 exists in gcc@12:)
    conflicts("%gcc@13:", when="@:2.14")
    conflicts("%gcc@:11", when="@2.17:")
    conflicts("%gcc@:9.3.0", when="@2.9:")
    conflicts("%gcc@:7.3.0")
    # https://github.com/tensorflow/tensorflow/issues/76908
    conflicts("%clang@:15", when="@2.18:")
    # https://github.com/tensorflow/tensorflow/issues/62416
    conflicts("%clang@17:", when="@:2.14")
    requires(
        "%cxx=llvm",
        "%cxx=apple-clang",
        policy="one_of",
        when="@2.21: ~rocm",
        msg="XLA compiles C++ to LLVM IR, which requires clang",
    )

    # https://github.com/bazelbuild/bazel/issues/31381
    # https://github.com/llvm/llvm-project/pull/223362
    patch("llvm-mirror.patch", when="@2.21.0")

    # https://github.com/tensorflow/tensorflow/issues/111876
    patch(
        "https://github.com/tensorflow/tensorflow/pull/128220.patch?full_index=1",
        sha256="c8e7001fe05d14956f171b129fcc625f3ddfcf4552577535c09171ea20b9bd90",
        when="@2.21",
    )

    # https://github.com/tensorflow/tensorflow/issues/103590
    patch(
        "https://github.com/tensorflow/tensorflow/pull/104948.patch?full_index=1",
        sha256="93314b87dc9960aa5320f672dbe559a4ad95ba4f35c2ddca6094d169947f7c78",
        when="@2.20",
    )
    conflicts("os=tahoe", when="@:2.19")

    # https://github.com/tensorflow/tensorflow/pull/98321
    patch(
        "https://github.com/tensorflow/tensorflow/commit/b9c263c3df2bb4926618a9c63e1dac45dc39c48a.patch?full_index=1",
        sha256="275116b21eb27b86a5119ec69bfb7a5c1a5e8b6a7040d2272b65dbdbe997e8b4",
        when="@2.20",
    )

    # Fix build error with CUDA
    patch(
        "https://github.com/tensorflow/tensorflow/pull/99046.patch?full_index=1",
        sha256="2912121c181de1a695f1ee791cf94f8d71fca4955e8095e506e814d07eac5825",
        when="@2.20",
    )

    # https://github.com/tensorflow/tensorflow/pull/125229
    patch(
        "https://github.com/tensorflow/tensorflow/commit/4a8dbbe3ae35c2ad269642bf38c3eb3719e34b7b.patch?full_index=1",
        sha256="93ba3cc8963694924078317e28b7a41d388abf51047b7d2e54c45d3f61a8ba4d",
        when="@2.20 %cxx=gcc",
    )

    # https://github.com/spack/spack/issues/49958
    patch(
        "https://github.com/tensorflow/tensorflow/pull/90563.patch?full_index=1",
        sha256="78b858380521f4624fd95bfa32fd038cdd8168b783c2a13502c4169431517618",
        when="@2.19",
    )

    # Fix build error with GCC 13
    # https://github.com/tensorflow/tensorflow/issues/84977
    patch(
        "https://github.com/tensorflow/tensorflow/pull/90558.patch?full_index=1",
        sha256="3c93c6226bbde3a4c2aedbac42bc136eacf8da65f5623f7effad437ebf2ba4aa",
        when="@2.19",
    )

    # https://github.com/tensorflow/tensorflow/issues/94277
    # https://github.com/tensorflow/tensorflow/pull/94289
    patch("h5py-3.13.0.patch", when="@2.18")

    # zlib is vendored and downloaded directly from zlib.org (or mirrors), but
    # old downloads are removed from that site immediately after a new release.
    # If the tf mirrors don't work, make sure the fallback is to something existing.
    patch(
        "https://github.com/tensorflow/tensorflow/commit/76b9fa22857148a562f3d9b5af6843402a93c15b.patch?full_index=1",
        sha256="f9e26c544da729cfd376dbd3b096030e3777d3592459add1f3c78b1b9828d493",
        when="@2.9:2.10.0",
    )

    # https://github.com/tensorflow/tensorflow/pull/89032
    patch(
        "allow-empty-config-environment-variables.patch",
        sha256="e061875c2ca9c157a7837d02afdd25205817def3460745523d5089bbeaa77d29",
        when="@1.4.0:2.19",
    )

    # Version 2.10 produces an error related to cuBLAS:
    # E tensorflow/stream_executor/cuda/cuda_blas.cc:2981] Unable to register
    # cuBLAS factory: Attempting to register factory for plugin cuBLAS when one
    # has already been registered
    # See https://github.com/tensorflow/tensorflow/issues/57663
    # This is fixed for 2.11 but 2.10 needs the following patch.
    patch(
        "https://github.com/tensorflow/tensorflow/commit/cd8cb49c977d8a460884cbd24f4cb9c20e532f0d.patch?full_index=1",
        sha256="d635ea6d6c1571505871d0caba3e2cd939ea0f4aff972095d552913a8109def3",
        when="@2.10",
    )

    # needed for protobuf 3.16+
    patch("example_parsing.patch", when="@:2.7 ^protobuf@3.16:")

    # allow linker to be found in PATH
    # https://github.com/tensorflow/tensorflow/issues/39263
    patch("null_linker_bin_path.patch", when="@2.5:2.19")

    # Reset import order to that of 2.4. Part of
    # https://bugs.gentoo.org/800824#c3 From the patch:
    # When tensorflow and python protobuf use the same instance of libprotobuf,
    # pywrap_tensorflow must be imported before anything else that would import
    # protobuf definitions.
    patch("0008-Fix-protobuf-errors-when-using-system-protobuf.patch", when="@2.5:2.6")

    # remove unnecessary symbol ignores that cause errors with new compilers
    # https://github.com/tensorflow/tensorflow/issues/62416
    patch(
        "https://raw.githubusercontent.com/getsolus/packages/dfc56ba57a8af8233a635e309b499ff5d27992f4/packages/t/tensorflow/files/fix-clang-18.diff",
        sha256="10d730b59284843d6c9ba92668b068582e51d5cdfc7ccfe8e26791ad0f41d4ac",
        when="@2.15",
    )

    # see https://github.com/tensorflow/tensorflow/issues/62490
    # and https://github.com/abseil/abseil-cpp/issues/1665
    patch("absl_neon.patch", when="@2.16.1:2.17 target=aarch64:")

    # reverting change otherwise the c467913 commit patch won't apply
    patch(
        "https://github.com/ROCm/tensorflow-upstream/commit/fd6b0a4356c66f5f30cedbc62b24f18d9e32806f.patch?full_index=1",
        sha256="43f1519dfc618b4fb568f760d559c063234248fa12c47a35c1cf3b7114756424",
        when="@2.16.1-rocm-enhanced +rocm",
        reverse=True,
    )
    patch(
        "https://github.com/ROCm/tensorflow-upstream/commit/c467913bf4411ce2681391f37a9adf6031d23c2c.patch?full_index=1",
        sha256="82554a84d19d99180a6bec274c6106dd217361e809b446e2e4bc4b6b979bdf7a",
        when="@2.16.1-rocm-enhanced +rocm",
    )
    patch(
        "https://github.com/ROCm/tensorflow-upstream/commit/f4f4e8698b90755b0b5ea2d9da1933b0b988b111.patch?full_index=1",
        sha256="a4c0fd62a0af3ba113c8933fa531dd17fa6667e507202a144715cd87fbdaf476",
        when="@2.16.1-rocm-enhanced +rocm",
    )
    patch(
        "https://github.com/ROCm/tensorflow-upstream/commit/8b7fcccb2914078737689347540cb79ace579bbb.patch?full_index=1",
        sha256="75a61a79ce3aae51fda920f677f4dc045374b20e25628626eb37ca19c3a3b4c4",
        when="@2.16.1-rocm-enhanced +rocm",
    )
    patch("set_jit_true.patch", when="@2.18.0-rocm-enhanced: +rocm")

    # Add missing targets to the system protobuf BUILD file so that TF can use
    # the system protobuf instead of the vendored one (TF issue #60667).
    # Guarded to @2.18:2.19 because the BUILD file structure was only analysed
    # for those versions; other versions may require different fixes.
    patch("system-protobuf-well-known-types.patch", when="@2.18:2.19")

    phases = ["configure", "build", "install"]

    def flag_handler(self, name, flags):
        spec = self.spec
        # ubuntu gcc has this workaround turned on by default in aarch64
        # and it causes issues with symbol relocation during link
        # note, archspec doesn't currently ever report cortex_a53!
        if (
            name == "ldflags"
            and spec.target.family == "aarch64"
            and "ubuntu" in spec.os
            and spec.satisfies("%gcc")
            and "cortex_a53" not in spec.target.name
        ):
            flags.append("-mno-fix-cortex-a53-843419")

        return (flags, None, None)

    # https://www.tensorflow.org/install/source
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        spec = self.spec

        # Avoid vendoring protobuf; only tested/analysed for @2.18:2.19
        if spec.satisfies("@2.18:2.19"):
            env.set("TF_SYSTEM_LIBS", "com_google_protobuf")

        # Please specify the location of python
        env.set("PYTHON_BIN_PATH", python.path)

        # Please input the desired Python library path to use
        env.set("PYTHON_LIB_PATH", python_platlib)
        env.set("TF_PYTHON_VERSION", str(spec["python"].version.up_to(2)))

        # Ensure swig is in PATH or set SWIG_PATH
        env.set("SWIG_PATH", spec["swig"].prefix.bin.swig)

        # Do you wish to build TensorFlow with MKL support?
        if "+mkl" in spec:
            env.set("TF_NEED_MKL", "1")

            # Do you wish to download MKL LIB from the web?
            env.set("TF_DOWNLOAD_MKL", "0")

            # Please specify the location where MKL is installed
            env.set("MKL_INSTALL_PATH", spec["mkl"].prefix)
        else:
            env.set("TF_NEED_MKL", "0")

        # Do you wish to build TensorFlow with jemalloc as malloc support?
        if "+jemalloc" in spec:
            env.set("TF_NEED_JEMALLOC", "1")
        else:
            env.set("TF_NEED_JEMALLOC", "0")

        # Do you wish to build TensorFlow with Google Cloud Platform support?
        if "+gcp" in spec:
            env.set("TF_NEED_GCP", "1")
        else:
            env.set("TF_NEED_GCP", "0")

        # Do you wish to build TensorFlow with Hadoop File System support?
        if "+hdfs" in spec:
            env.set("TF_NEED_HDFS", "1")
        else:
            env.set("TF_NEED_HDFS", "0")

        # Do you wish to build TensorFlow with Amazon AWS Platform support?
        if "+aws" in spec:
            env.set("TF_NEED_AWS", "1")
            env.set("TF_NEED_S3", "1")
        else:
            env.set("TF_NEED_AWS", "0")
            env.set("TF_NEED_S3", "0")

        # Do you wish to build TensorFlow with XLA JIT support?
        if "+xla" in spec:
            env.set("TF_ENABLE_XLA", "1")
        else:
            env.set("TF_ENABLE_XLA", "0")

        # Do you wish to build TensorFlow with GDR support?
        if "+gdr" in spec:
            env.set("TF_NEED_GDR", "1")
        else:
            env.set("TF_NEED_GDR", "0")

        # Do you wish to build TensorFlow with VERBS support?
        if "+verbs" in spec:
            env.set("TF_NEED_VERBS", "1")
        else:
            env.set("TF_NEED_VERBS", "0")

        # Do you wish to build TensorFlow with nGraph support?
        if "+ngraph" in spec:
            env.set("TF_NEED_NGRAPH", "1")
        else:
            env.set("TF_NEED_NGRAPH", "0")

        # Do you wish to build TensorFlow with OpenCL SYCL support?
        if "+opencl" in spec:
            env.set("TF_NEED_OPENCL_SYCL", "1")
            env.set("TF_NEED_OPENCL", "1")

            # Please specify which C++ compiler should be used as the host
            # C++ compiler
            env.set("HOST_CXX_COMPILER", spack_cxx)

            # Please specify which C compiler should be used as the host
            # C compiler
            env.set("HOST_C_COMPILER", spack_cc)

            # Do you wish to build TensorFlow with ComputeCPP support?
            if "+computecpp" in spec:
                env.set("TF_NEED_COMPUTECPP", "1")

                # Please specify the location where ComputeCpp is installed
                env.set("COMPUTECPP_TOOLKIT_PATH", spec["computecpp"].prefix)
            else:
                env.set("TF_NEED_COMPUTECPP", "0")

                # Please specify the location of the triSYCL include directory
                env.set("TRISYCL_INCLUDE_DIR", spec["trisycl"].prefix.include)
        else:
            env.set("TF_NEED_OPENCL_SYCL", "0")
            env.set("TF_NEED_OPENCL", "0")

        # Do you wish to build TensorFlow with ROCm support?
        if "+rocm" in spec:
            env.set("TF_NEED_ROCM", "1")
            if not spec["hip"].external:
                if spec.satisfies("@:2.21.0"):
                    env.set(
                        "TF_ROCM_AMDGPU_TARGETS",
                        ",".join(self.spec.variants["amdgpu_target"].value),
                    )
                env.set("LLVM_PATH", spec["llvm-amdgpu"].prefix)

                if spec.satisfies("@:2.18"):
                    env.set("TF_HIPBLASLT", "0")
                    env.set("MIOPEN_PATH", spec["miopen-hip"].prefix)
                    env.set("ROCTRACER_PATH", spec["roctracer-dev"].prefix)
                    for pkg_dep in rocm_dependencies:
                        pkg_dep_cap = pkg_dep.upper().replace("-", "_")
                        env.set(f"{pkg_dep_cap}_PATH", spec[pkg_dep].prefix)
                else:
                    transitive_rocm_dependencies = [
                        "hipblas-common",
                        "rocprofiler-register",
                        "hsakmt-roct",
                        "comgr",
                        "aqlprofile",
                        "hsa-amd-aqlprofile",
                        "hipblaslt",
                        "rocprofiler-sdk",
                        "roctracer-dev",
                        "hip",
                        "rocm-core",
                        "roctracer-dev",
                        "hsa-rocr-dev",
                        "rocminfo",
                        "rocsparse",
                        "amdsmi",
                    ]
                    for pkg_dep in transitive_rocm_dependencies:
                        if self.spec.satisfies(f"^{pkg_dep}"):
                            rocm_dependencies.append(pkg_dep)
                    for pkg_dep in rocm_dependencies:
                        env.prepend_path("TF_ROCM_MULTIPLE_PATHS", spec[pkg_dep].prefix)
                    env.prune_duplicate_paths("TF_ROCM_MULTIPLE_PATHS")
                    if spec.satisfies("@2.22.0:"):
                        # XLA is not compatible with multiple ROCm paths if a singular
                        # ROCM_PATH is set. The HIPCC flags also pass --rocm-path, so unset
                        # them as well.
                        env.unset("HIPCC_COMPILE_FLAGS_APPEND")
                        env.unset("HIPCC_LINK_FLAGS_APPEND")
                        env.unset("ROCM_PATH")
        else:
            env.set("TF_NEED_ROCM", "0")

        # Do you wish to build TensorFlow with CUDA support?
        if "+cuda" in spec:
            env.set("TF_NEED_CUDA", "1")
            env.set("CUDA_NVCC", "1")

            # Do you want to use clang as CUDA compiler?
            env.set("TF_CUDA_CLANG", "0")

            # Please specify which gcc nvcc should use as the host compiler
            env.set("GCC_HOST_COMPILER_PATH", spack_cc)

            cuda_paths = [spec["cuda"].prefix, spec["cudnn"].prefix]

            # Do you wish to build TensorFlow with TensorRT support?
            if "+tensorrt" in spec:
                env.set("TF_NEED_TENSORRT", "1")

                cuda_paths.append(spec["tensorrt"].prefix)

                # Please specify the TensorRT version you want to use
                env.set("TF_TENSORRT_VERSION", str(spec["tensorrt"].version.up_to(1)))

                # Please specify the location where TensorRT is installed
                env.set("TENSORRT_INSTALL_PATH", spec["tensorrt"].prefix)
            else:
                env.set("TF_NEED_TENSORRT", "0")
                env.unset("TF_TENSORRT_VERSION")

            # Please specify the CUDA SDK version you want to use
            env.set("TF_CUDA_VERSION", str(spec["cuda"].version.up_to(2)))

            # Please specify the cuDNN version you want to use
            env.set("TF_CUDNN_VERSION", str(spec["cudnn"].version.up_to(1)))

            if "+nccl" in spec:
                cuda_paths.append(spec["nccl"].prefix)

                # Please specify the locally installed NCCL version to use
                env.set("TF_NCCL_VERSION", str(spec["nccl"].version.up_to(1)))

                # Please specify the location where NCCL is installed
                env.set("NCCL_INSTALL_PATH", spec["nccl"].prefix)
                env.set("NCCL_HDR_PATH", spec["nccl"].prefix.include)
            else:
                env.unset("TF_NCCL_VERSION")

            # Please specify the comma-separated list of base paths to
            # look for CUDA libraries and headers
            env.set("TF_CUDA_PATHS", ",".join(cuda_paths))

            # Please specify the location where CUDA toolkit is installed
            env.set("CUDA_TOOLKIT_PATH", spec["cuda"].prefix)

            # Please specify the location where CUDNN library is installed
            env.set("CUDNN_INSTALL_PATH", spec["cudnn"].prefix)

            # Please specify a list of comma-separated CUDA compute
            # capabilities you want to build with. You can find the compute
            # capability of your device at:
            # https://developer.nvidia.com/cuda-gpus.
            # Please note that each additional compute capability significantly
            # increases your build time and binary size, and that TensorFlow
            # only supports compute capabilities >= 3.5
            capabilities = CudaPackage.compute_capabilities(spec.variants["cuda_arch"].value)
            env.set("TF_CUDA_COMPUTE_CAPABILITIES", ",".join(capabilities))
            env.set("HERMETIC_CUDA_COMPUTE_CAPABILITIES", ",".join(capabilities))
        else:
            env.set("TF_NEED_CUDA", "0")

        # Do you want to use Clang to build TensorFlow?
        if "%clang" in spec:
            env.set("TF_NEED_CLANG", "1")
            env.set("CLANG_COMPILER_PATH", spack_cc)
        else:
            env.set("TF_NEED_CLANG", "0")

        # Do you wish to download a fresh release of clang? (Experimental)
        env.set("TF_DOWNLOAD_CLANG", "0")

        # Do you wish to build TensorFlow with MPI support?
        if "+mpi" in spec:
            env.set("TF_NEED_MPI", "1")

            # Please specify the MPI toolkit folder
            env.set("MPI_HOME", spec["mpi"].prefix)
        else:
            env.set("TF_NEED_MPI", "0")
            env.unset("MPI_HOME")

        # Please specify optimization flags to use during compilation when
        # bazel option '--config=opt' is specified
        env.set("CC_OPT_FLAGS", microarchitecture_flags(self.spec, "c"))

        # Would you like to interactively configure ./WORKSPACE for
        # Android builds?
        if "+android" in spec:
            env.set("TF_SET_ANDROID_WORKSPACE", "1")

            # Please specify the home path of the Android NDK to use
            env.set("ANDROID_NDK_HOME", spec["android-ndk"].prefix)
            env.set("ANDROID_NDK_API_LEVEL", str(spec["android-ndk"].version))

            # Please specify the home path of the Android SDK to use
            env.set("ANDROID_SDK_HOME", spec["android-sdk"].prefix)
            env.set("ANDROID_SDK_API_LEVEL", str(spec["android-sdk"].version))

            # Please specify the Android SDK API level to use
            env.set("ANDROID_API_LEVEL", str(spec["android-sdk"].version))

            # Please specify an Android build tools version to use
            env.set("ANDROID_BUILD_TOOLS_VERSION", str(spec["android-sdk"].version))
        else:
            env.set("TF_SET_ANDROID_WORKSPACE", "0")

        # Do you wish to build TensorFlow with iOS support?
        if "+ios" in spec:
            env.set("TF_CONFIGURE_IOS", "1")
        else:
            env.set("TF_CONFIGURE_IOS", "0")

        # set tmpdir to a non-NFS filesystem
        # (because bazel uses ~/.cache/bazel)
        # TODO: This should be checked for non-nfsy filesystem, but the current
        #       best idea for it is to check
        #           subprocess.call([
        #               'stat', '--file-system', '--format=%T', tmp_path
        #       ])
        #       to not be nfs. This is only valid for Linux and we'd like to
        #       stay at least also OSX compatible
        tmp_path = tempfile.mkdtemp(prefix="spack")
        env.set("TEST_TMPDIR", tmp_path)

    def configure(self, spec, prefix):
        # NOTE: configure script is interactive. If you set the appropriate environment variables,
        # this interactivity is skipped. Use `spack build-env` to determine which environment
        # variables must be set for a particular version.
        configure(input=subprocess.DEVNULL)

    @run_after("configure")
    def post_configure_fixes(self):
        spec = self.spec

        if spec.satisfies("@2.17:") and ("patchelf" in spec):
            filter_file(
                "patchelf",
                spec["patchelf"].prefix.bin.patchelf,
                "tensorflow/tools/pip_package/build_pip_package.py",
                string=True,
            )

        # make sure xla is actually turned off
        if spec.satisfies("~xla"):
            if spec.satisfies("@:2.19"):
                join = " "
                build = ""
            else:
                join = "="
                build = "build "
            filter_file(
                f"{build}--define{join}with_xla_support=true",
                f"{build}--define{join}with_xla_support=false",
                ".tf_configure.bazelrc",
            )

        if spec.satisfies("~android"):
            # env variable is somehow ignored -> brute force
            # TODO: find a better solution
            filter_file(r"if workspace_has_any_android_rule\(\)", r"if True", "configure.py")

        if spec.satisfies("~gcp"):
            # google cloud support seems to be installed on default, leading
            # to boringssl error manually set the flag to false to avoid
            # installing gcp support
            # https://github.com/tensorflow/tensorflow/issues/20677#issuecomment-404634519
            filter_file(
                r"--define with_gcp_support=true",
                r"--define with_gcp_support=false",
                ".tf_configure.bazelrc",
            )

        if spec.satisfies("@:1.19~opencl"):
            # 1.8.0 and 1.9.0 aborts with numpy import error during python_api
            # generation somehow the wrong PYTHONPATH is used...
            # set --distinct_host_configuration=false as a workaround
            # https://github.com/tensorflow/tensorflow/issues/22395#issuecomment-431229451
            with open(".tf_configure.bazelrc", mode="a") as f:
                f.write("build --distinct_host_configuration=false\n")
                f.write('build --action_env PYTHONPATH="{0}"\n'.format(env["PYTHONPATH"]))

        if spec.satisfies("+cuda"):
            libs = spec["cuda"].libs.directories
            libs.extend(spec["cudnn"].libs.directories)
            if "+nccl" in spec:
                libs.extend(spec["nccl"].libs.directories)

            if "+tensorrt" in spec:
                libs.extend(spec["tensorrt"].libs.directories)
            slibs = ":".join(libs)

            with open(".tf_configure.bazelrc", mode="a") as f:
                f.write('build --action_env LD_LIBRARY_PATH="' + slibs + '"')

        if spec.satisfies("+rocm"):
            before = r"/usr/lib/llvm-\d+/bin/clang"
            after = spec["llvm-amdgpu"].prefix.bin.clang
            filter_file(before, after, ".bazelrc")

        # https://github.com/google/highway/issues/2705
        # Highway 1.3.0 and 1.4.0 cannot compile newer CPU targets correctly with Clang 22+.
        # Disable targets that require instructions newer than the selected CPU.
        if spec.satisfies("@2.21: target=x86_64:") and (
            spec.satisfies("+rocm %llvm-amdgpu@7.2:") or spec.satisfies("~rocm %cxx=llvm@22:")
        ):
            if "avx512f" not in spec.target:
                disabled_targets = "HWY_AVX3|HWY_AVX3_DL|HWY_AVX3_ZEN4|HWY_AVX3_SPR|HWY_AVX10_2"
            elif spec.satisfies("target=skylake_avx512"):
                disabled_targets = "HWY_AVX3_SPR|HWY_AVX10_2"
            else:
                disabled_targets = None

            if disabled_targets:
                with open(".tf_configure.bazelrc", mode="a") as f:
                    for opt in ("copt", "host_copt"):
                        f.write(f"build --{opt}=-DHWY_DISABLED_TARGETS=({disabled_targets})\n")

    def write_python_toolchain(self):
        # Shebangs are limited to 256 bytes, the python prefix can be longer.
        shebang = join_path(self.stage.path, "python3")
        if not os.path.lexists(shebang):
            symlink(python.path, shebang)
        mkdirp("spack_python")
        with open(join_path("spack_python", "BUILD"), "w") as f:
            f.write(
                f"""\
load("@rules_python//python:py_runtime.bzl", "py_runtime")
load("@rules_python//python:py_runtime_pair.bzl", "py_runtime_pair")

py_runtime(
    name = "py3",
    interpreter_path = "{python.path}",
    python_version = "PY3",
    stub_shebang = "#!{shebang}",
)

py_runtime_pair(name = "pair", py3_runtime = ":py3")

toolchain(
    name = "toolchain",
    toolchain = ":pair",
    toolchain_type = "@bazel_tools//tools/python:toolchain_type",
)
"""
            )

        # Provide the system protobuf include path for the link_proto_files genrule
        # in third_party/systemlibs/protobuf.BUILD (used when TF_SYSTEM_LIBS includes
        # com_google_protobuf). The genrule uses $(PROTOBUF_INCLUDE_PATH) as a Bazel
        # make-variable set via --define.
        if spec.satisfies("@2.18:2.19"):
            with open(".tf_configure.bazelrc", mode="a") as f:
                f.write(
                    f"build --define=PROTOBUF_INCLUDE_PATH={spec['protobuf'].prefix.include}\n"
                )

    def build(self, spec, prefix):
        # Bazel needs the directory to exist on install
        mkdirp(python_platlib)
        tmp_path = env["TEST_TMPDIR"]

        # https://docs.bazel.build/versions/master/command-line-reference.html
        args = [
            # Don't allow user or system .bazelrc to override build settings
            "--nohome_rc",
            "--nosystem_rc",
            # Bazel does not work properly on NFS, switch to /tmp
            "--output_user_root=" + tmp_path,
            "build",
            # Spack logs don't handle colored output well
            "--color=no",
            "--jobs={0}".format(make_jobs),
            "--config=opt",
            # Enable verbose output for failures
            "--verbose_failures",
        ]

        if spec.satisfies("%bazel@:3.5"):
            # removed in bazel 3.6
            args.append("--incompatible_no_support_tools_in_action_inputs=false")

        # See .bazelrc for when each config flag is supported
        if "+mkl" in spec:
            args.append("--config=mkl")

        if "+monolithic" in spec:
            args.append("--config=monolithic")

        if "+gdr" in spec:
            args.append("--config=gdr")

        if "+verbs" in spec:
            args.append("--config=verbs")

        if "+ngraph" in spec:
            args.append("--config=ngraph")

        if "+dynamic_kernels" in spec:
            args.append("--config=dynamic_kernels")

        if "+cuda" in spec:
            args.append("--config=cuda")
            if spec.satisfies("@2.18:"):
                args.append("--config=cuda_wheel")

        if "+rocm" in spec:
            if spec.satisfies("@2.22.0:"):
                args.append("--config=rocm_clang_local")
                # Enable resolution so the ROCm crosstool wrapper (hipcc) is used.
                args.append("--incompatible_enable_cc_toolchain_resolution")
                # Links pass -fuse-ld=lld, which Bazel does not find on PATH.
                lld = join_path(spec["llvm-amdgpu"].prefix.bin, "ld.lld")
                args.append(f"--host_linkopt=-fuse-ld={lld}")
                args.append(f"--linkopt=-fuse-ld={lld}")
                args.append(
                    "--repo_env=TF_ROCM_AMDGPU_TARGETS="
                    + ",".join(self.spec.variants["amdgpu_target"].value)
                )
            else:
                args.append("--config=rocm")

        if "~aws" in spec:
            args.append("--config=noaws")

        if "~gcp" in spec:
            args.append("--config=nogcp")

        if "~hdfs" in spec:
            args.append("--config=nohdfs")

        if "~nccl" in spec:
            args.append("--config=nonccl")

        # https://github.com/tensorflow/tensorflow/issues/63080
        if self.spec.satisfies("@2.14:"):
            args.append(f"--define=with_numa_support={'+numa' in spec}")
        else:
            if "+numa" in spec:
                args.append("--config=numa")

        args.append("--config=v2")

        if spec.satisfies("@2.17:"):
            self.write_python_toolchain()
            args.append("--extra_toolchains=//spack_python:toolchain")

        if spec.satisfies("@2.21:"):
            args.append("--config=clang_local")

        if self.spec.satisfies("@2.18.0-rocm-enhanced: +rocm"):
            buildpath = join_path(
                self.stage.source_path, "bazel-bin/tensorflow/tools/pip_package/wheel_house/"
            )
            args.append(f"--repo_env=OUTPUT_PATH={buildpath}")
            if self.spec.satisfies("@2.20:") and not self.spec["hip"].external:
                args.append("--@local_config_rocm//rocm:rocm_path_type=multiple")
        # https://github.com/tensorflow/tensorflow/issues/63298
        if self.spec.satisfies("@2.17:"):
            args.append("//tensorflow/tools/pip_package:wheel")
        else:
            args.append("//tensorflow/tools/pip_package:build_pip_package")

        bazel(*args)

        if self.spec.satisfies("@:2.16"):
            build_pip_package = Executable(
                "bazel-bin/tensorflow/tools/pip_package/build_pip_package"
            )
            buildpath = join_path(self.stage.source_path, "spack-build")
            build_pip_package("--src", buildpath)

    def install(self, spec, prefix):
        tmp_path = env["TEST_TMPDIR"]
        if self.spec.satisfies("@2.17:"):
            buildpath = join_path(
                self.stage.source_path, "bazel-bin/tensorflow/tools/pip_package/wheel_house/"
            )
            with working_dir(buildpath):
                wheel = glob.glob("*.whl")[0]
                pip(*PythonPipBuilder.std_args(), f"--prefix={self.prefix}", wheel)
        else:
            buildpath = join_path(self.stage.source_path, "spack-build")
            with working_dir(buildpath):
                pip(*PythonPipBuilder.std_args(), f"--prefix={self.prefix}", ".")

        remove_linked_tree(tmp_path)
