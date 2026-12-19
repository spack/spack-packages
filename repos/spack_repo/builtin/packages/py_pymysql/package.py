# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPymysql(PythonPackage):
    """Pure-Python MySQL client library"""

    homepage = "https://github.com/PyMySQL/PyMySQL/"
    pypi = "pymysql/PyMySQL-0.9.2.tar.gz"

    license("MIT")

    version("1.2.4", sha256="491558165b8e11f3644c5f9cfb30cc9c9111ffd54e53d3aa91b9a0a20be2294f")
    version("1.2.3", sha256="d5b288529782e536ae171866df3ca9dc4f6cbfb3cc2f18e6f837fbb90dbc262b")
    version("1.2.2", sha256="26b81847ae4a6c0aace8bfd1575774d8e247957b46691550acd7c33084f96123")
    version("1.2.1", sha256="707ac743d0e3bde3f1a8210ce5ecb1814fd40a0bbb04a17c9e8a9553836a4a4a")
    version("1.2.0", sha256="6c7b17ca686988104d7426c27895b455cdeea3e9d3ceb1270f0c3704fead8c33")
    version("1.1.3", sha256="e70ebf2047a4edf6138cf79c68ad418ef620af65900aa585c5e8bfc95044d43a")
    version("1.1.2", sha256="4961d3e165614ae65014e361811a724e2044ad3ea3739de9903ae7c21f539f03")
    version("1.1.1", sha256="e127611aaf2b417403c60bf4dc570124aeb4a57f5f37b8e95ae399a42f904cd0")
    version("1.1.0", sha256="4f13a7df8bf36a51e81dd9f3605fede45a4878fe02f9236349fd82a3f0612f96")
    version("1.0.3", sha256="3dda943ef3694068a75d69d071755dbecacee1adf9a1fc5b206830d2b67d25e8")
    version("1.0.2", sha256="816927a350f38d56072aeca5dfb10221fe1dc653745853d30a216637f5d7ad36")
    version("1.0.1", sha256="b46be62180008086fa9365a91c39a8853066ea5e8cde3a1e24491fb7de4b9286")
    version("1.0.0", sha256="b2508a7dc6b626210e52f711d2c2361d102d8d9b8b144e63b2512e748de1a49b")
    version("0.10.1", sha256="263040d2779a3b84930f7ac9da5132be0fefcd6f453a885756656103f8ee1fdd")
    version("0.10.0", sha256="e14070bc84e050e0f80bf6063e31d276f03a0bb4d46b9eca2854566c4ae19837")
    version("0.9.3", sha256="d8c059dcd81dedb85a9f034d5e22dcb4442c0b201908bede99e306d65ea7c8e7")
    version("0.9.2", sha256="9ec760cbb251c158c19d6c88c17ca00a8632bac713890e465b2be01fdc30713f")

    depends_on("py-setuptools", type="build")
    depends_on("py-cryptography", type=("build", "run"))

    def url_for_version(self, version):
        name = "PyMySQL"
        if version >= Version("1.1.1"):
            name = "pymysql"

        return "https://files.pythonhosted.org/packages/source/p/pymysql/{name}-{version}.tar.gz".format(
            name=name, version=version
        )
