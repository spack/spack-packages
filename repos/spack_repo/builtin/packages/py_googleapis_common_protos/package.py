# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGoogleapisCommonProtos(PythonPackage):
    """Common protobufs used in Google APIs."""

    homepage = "https://github.com/googleapis/python-api-common-protos"
    pypi = "googleapis-common-protos/googleapis_common_protos-1.6.0.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("1.76.0", sha256="71db0e44a1d4c2dd024ebad44ca67129cc1e2892e4861df466764749d5ef8642")
    version("1.72.0", sha256="e55a601c1b32b52d7a3e65f43563e2aa61bcd737998ee672ac9b951cd49319f5")
    version("1.63.0", sha256="17ad01b11d5f1d0171c06d3ba5c04c54474e883b66b949722b4938ee2694ef4e")
    version("1.58.0", sha256="c727251ec025947d545184ba17e3578840fc3a24a0516a020479edab660457df")
    version("1.57.1", sha256="e877f2f041b640b4888b6917dde4f44515ab938bf744c4dbc06f11f0e8ed56b5")
    version("1.56.4", sha256="c25873c47279387cfdcbdafa36149887901d36202cb645a0e4f29686bf6e4417")
    version("1.55.0", sha256="53eb313064738f45d5ac634155ae208e121c963659627b90dfcb61ef514c03e1")
    version("1.52.0", sha256="560716c807117394da12cecb0a54da5a451b5cf9866f1d37e9a5e2329a665351")
    version("1.6.0", sha256="e61b8ed5e36b976b487c6e7b15f31bb10c7a0ca7bd5c0e837f4afab64b53a0c6")

    variant(
        "grpc",
        default=False,
        description="Enable support for gRPC Remote Procedure Call framework.",
    )

    depends_on("python@3.10:", when="@1.75.1:", type=("build", "run"))
    depends_on("python@3.9:", when="@1.74:", type=("build", "run"))
    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("py-protobuf@6.33.5:7", when="@1.75.1:")
        depends_on("py-protobuf@4.25.8:7", when="@1.74:1.75.0")
        depends_on("py-protobuf@3.20.2:6", when="@1.72:1.73")
        depends_on("py-protobuf@3.19.5:4", when="@1.58:1.63")
        depends_on("py-protobuf@3.15.0:4", when="@1.56.1:1.57")
        depends_on("py-protobuf@3.12.0:4", when="@1.53:1.56.0")
        depends_on("py-protobuf@3.6.0:", when="@1.6:")

    conflicts("py-protobuf@3.20:3.20.1,4.21.1:4.21.5")

    with when("+grpc"), default_args(type="run"):
        depends_on("py-grpcio@1.59:1", when="@1.75.1:")
        depends_on("py-grpcio@1.44:1", when="@1.57:")
        depends_on("py-grpcio@1:")

    def url_for_version(self, version):
        url = "https://files.pythonhosted.org/packages/source/g/{0}/{0}-{1}.tar.gz"
        if version >= Version("1.64"):
            name = "googleapis_common_protos"
        else:
            name = "googleapis-common-protos"
        return url.format(name, version)
