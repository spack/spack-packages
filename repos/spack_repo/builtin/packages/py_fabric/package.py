# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFabric(PythonPackage):
    """High level SSH command execution."""

    homepage = "http://fabfile.org/"
    pypi = "fabric/fabric-2.5.0.tar.gz"

    license("BSD-2-Clause")

    version("3.2.3", sha256="dcbd2c47ad87688facaef5cc11aab6d1ec9ed05645fed97a5de7204d5d17cc44")
    version("2.5.0", sha256="24842d7d51556adcabd885ac3cf5e1df73fc622a1708bf3667bf5927576cdfa6")

    depends_on("py-setuptools", type="build")
    depends_on("py-invoke@1.3:1", type=("build", "run"), when="@:2")
    depends_on("py-invoke@2:", type=("build", "run"), when="@3:")
    depends_on("py-invoke@:2", type=("build", "run"), when="@3.2.3:")
    depends_on("py-paramiko@2.4:", type=("build", "run"))
    depends_on("py-decorator@5:", type=("build", "run"), when="@3.1:")
    depends_on("py-deprecated@1.2:", type=("build", "run"), when="@3.2.1:")
