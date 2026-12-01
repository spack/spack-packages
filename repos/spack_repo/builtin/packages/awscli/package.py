##############################################################################
# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class Awscli(PythonPackage):
    """This package provides a unified command line interface to
    Amazon Web Services"""

    pypi = "awscli/awscli-1.16.308.tar.gz"

    maintainers("robertexternbrink")

    version("1.46.3", sha256="9b1146f4159bdf98688d900e2ffd0ac05c18f7fb28641c6b0817e64574e3ce1f")
    version("1.45.40", sha256="d1555eed16b08cf3948eda040598f5f4c3c17bd6b7760cea5ba2ce63128cc8e6")
    version("1.29.41", sha256="c029edd2c0bd72fb49cefe1a8f83ce2b46ba31ab45769677f7ba0771461078cb")
    version("1.27.84", sha256="a27a7d1f3efa9dd2acf9d8bd72b939337d53da4ac71721cde6d5dff94aa446f7")
    version("1.27.56", sha256="58fd7122547db71646c053c914bd4f9b673356dd8c9520ae6d35560a8aec208b")
    version("1.16.308", sha256="3632fb1db2538128509a7b5e89f2a2c4ea3426bec139944247bddc4d79bf7603")
    version("1.16.179", sha256="6a87114d1325358d000abe22b2103baae7b91f053ff245b9fde33cb0affb5e4f")

    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.7:", when="@1.25:")
        depends_on("python@3.8:", when="@1.32:")
        depends_on("python@3.9:", when="@1.39:")
        depends_on("python@3.10:", when="@1.45:")

        # py-botocore is pinned to the patch version number
        depends_on("py-botocore@1.43.40", when="@1.45.40")
        depends_on("py-botocore@1.31.41", when="@1.29.41")
        depends_on("py-botocore@1.29.84", when="@1.27.84")
        depends_on("py-botocore@1.29.56", when="@1.27.56")
        depends_on("py-botocore@1.13.44", when="@1.16.308")
        depends_on("py-botocore@1.12.169", when="@1.16.179")

        depends_on("py-colorama@0.2.5:0.4.6", when="@1.32.93:")
        depends_on("py-colorama@0.2.5:0.4.4", when="@1.27:1.32.92")
        depends_on("py-colorama@0.2.5:0.3.9", when="@1.16")

        depends_on("py-docutils@0.18.1:0.19", when="@1.39:")
        depends_on("py-docutils@0.10:0.16", when="@1.27:1.38")
        depends_on("py-docutils@0.10:0.15", when="@1.16")

        depends_on("py-pyyaml@3.10:6.0", when="@1.29.4:")
        depends_on("py-pyyaml@3.10:5.4", when="@1.27:1.29.3")
        depends_on("py-pyyaml@3.10:5.2", when="@1.16")

        depends_on("py-rsa@3.1.2:4.7", when="@1.27:")
        depends_on("py-rsa@3.1.2:3.5.0", when="@1.16")

        depends_on("py-s3transfer@0.19", when="@1.45.40:1.45")
        depends_on("py-s3transfer@0.6", when="@1.27:1.29")
        depends_on("py-s3transfer@0.2", when="@1.16")

        # AWS CLI bundles botocore and s3transfer starting with 1.46.
        depends_on("py-jmespath@0.7.1:1", when="@1.46:")
        depends_on("py-python-dateutil@2.1:2", when="@1.46:")
        depends_on("py-urllib3@1.25.4:2", when="@1.46:")

    conflicts("^py-urllib3@=2.2.0", when="@1.46:")
