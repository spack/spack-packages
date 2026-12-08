# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyS3fs(PythonPackage):
    """S3FS builds on aiobotocore to provide a convenient Python filesystem
    interface for S3."""

    homepage = "https://s3fs.readthedocs.io/en/latest/"
    pypi = "s3fs/s3fs-0.5.2.tar.gz"

    license("BSD-3-Clause")

    version("2026.9.0", sha256="ec078ff0122d28fd21d36ea4987794e4f42ecd6e8785eeaa083208771c1464e5")
    version("2026.7.0", sha256="76b062d1b2bc7bf4bcd9e7d8f1eb2b5dd9d5cee96ce888664c4ddb5f563146bf")
    version("2026.6.0", sha256="b28de7082d0a4f72392884bdc497e34a4a1582f675d214c7da0acf6e950a0083")
    version("2026.4.0", sha256="5bdce0abb00b0435ee150807a45fea727451dbc22de4cbc116464f8504ab9d37")
    version("2026.3.0", sha256="ce8b30a9dc5e01c5127c96cb7377290243a689a251ef9257336ac29d72d7b0d8")
    version("2026.2.0", sha256="91cb2a9f76e35643b76eeac3f47a6165172bb3def671f76b9111c8dd5779a2ac")
    version("2026.1.0", sha256="b7a352dfb9553a2263b7ea4575d90cd3c64eb76cfc083b99cb90b36b31e9d09d")
    version("2025.9.0", sha256="6d44257ef19ea64968d0720744c4af7a063a05f5c1be0e17ce943bef7302bc30")
    version("2025.7.0", sha256="5e7f9ec0cad7745155e3eb86fae15b1481fa29946bf5b3a4ce3a60701ce6022d")
    version("2025.5.1", sha256="84beffa231b8ed94f8d667e93387b38351e1c4447aedea5c2c19dd88b7fcb658")
    version("2025.5.0", sha256="8ddbdc83c98ed55c7397a295596a7106de6f7a126c45798a95ad4d280edb3611")
    version("2025.3.2", sha256="6798f896ec76dd3bfd8beb89f0bb7c5263cb2760e038bae0978505cd172a307c")
    version("2025.3.1", sha256="6c1c06f263cf886976931c37d64d77494c1490f02eb36e5016ef12fd6165dee3")
    version("2025.3.0", sha256="446dd539eb0d0678209723cb7ad1bedbb172185b0d34675b09be1ad81843a644")
    version("2025.2.0", sha256="d94b985f55add51c655e9ca9b4ceecb5c4b6389aecde162bdebc89f489a4e9f2")
    version("2025.12.0", sha256="8612885105ce14d609c5b807553f9f9956b45541576a17ff337d9435ed3eb01f")
    version("2025.10.0", sha256="e8be6cddc77aceea1681ece0f472c3a7f8ef71a0d2acddb1cc92bb6afa3e9e4f")
    version("2024.9.0", sha256="6493705abb50374d6b7994f9616d27adbdd8a219c8635100bdc286382efd91f5")
    version("2024.6.1", sha256="6c2106d6c34fbfbb88e3d20c6f3572896d5ee3d3512896696301c21a3c541bea")
    version("2024.6.0", sha256="a59020ededc61e9666f1e473ce4aa28764e5f7b3c97414beb15cd9be522a87b6")
    version("2024.5.0", sha256="b03471ae0d066b275b7dd0b0383cc5a93538ef40b2f6e730ce447bce849c1e32")
    version("2024.3.1", sha256="1b8bc8dbd65e7b60f5487378f6eeffe1de59aa72caa9efca6dad6ab877405487")
    version("2024.3.0", sha256="a663235c8adb7e6bbc45a75292c9395b0fbd580bb394adc4ced9e8ad4bd864da")
    version("2024.2.0", sha256="f8064f522ad088b56b043047c825734847c0269df19f2613c956d4c20de15b62")
    version("2024.12.0", sha256="1b0f3a8f5946cca5ba29871d6792ab1e4528ed762327d8aefafc81b73b99fd56")
    version("2024.10.0", sha256="58b8c3650f8b99dbedf361543da3533aac8707035a104db5d80b094617ad4a3f")
    version("2023.9.2", sha256="64cccead32a816422dd9ae1d693c5d6354d99f64ae26c56388f1d8e1c7858321")
    version("2023.9.1", sha256="42e1821ed94c1607c848853d1d715ebcd25c13380b6f510c2cb498c7e5b3e674")
    version("2023.9.0", sha256="35057d4d59722cab9fe91c9a30147e3e5bddfc55ec14fde8776c512179c823dd")
    version("2023.6.0", sha256="63fd8ddf05eb722de784b7b503196107f2a518061298cf005a8a4715b4d49117")
    version("2023.5.0", sha256="106b5d9a1000e6af413f918156ba4b96789ac832b7e08c99d186eb08164e6981")
    version("2023.4.0", sha256="963ee2e070e03e2952d535dbc6fd2b341869fcd16006cf74b90bcf39fd26cded")
    version("2023.3.0", sha256="5c154ded38e3c3d8f0eba7fec2706f29b41e0c395f19fbfef3ba8e70c685b049")
    version("2023.12.2", sha256="b5ec07062481bbb45cb061b31984c7188d106e292c27033039e024e4ba5740dc")
    version("2023.12.1", sha256="63e429bb6b5e814568cacd3f2a8551fc35493e8c418ddfcb44e6f86aa8696ccd")
    version("2023.12.0", sha256="e2dcdee4a3767892cd7b5b62361dab07a5dae977d0a2c89d960b702447cc5b22")
    version("2023.10.0", sha256="c40f238ccc9fefff3f6d09d4b5762abd6c913ba42e1a328976b54d038901b835")
    version("2023.1.0", sha256="8b2e28372423e93f26312208a9272e22a962ddd0a79d63f9a68693b6af5ff187")
    version("2022.8.2", sha256="3ca0701a89a9e125a28de90829d19f96f41ddb1d8b4379076c29ed82c4af86cd")
    version("2022.8.1", sha256="1d0f8e276f0ae313a274cf60901f4e70ec9768f39c6420909d07fd8b526488b8")
    version("2022.8.0", sha256="2bff0123b755d9078faf4e61d34fa33f8d78432eeeb8bd6242e6740444a36fcf")
    version("2022.7.1", sha256="4883d682cb96b769fca568dbbcaa33ff457ac8077a03af221e6f253adac05771")
    version("2022.7.0", sha256="9c1771059e3dff7ceeea3ddc3a208ee6ceb3b082152ec926a36237216ef9ad48")
    version("2022.5.0", sha256="b40a3cbfaf80cbabaf0e332331117ccac69290efdac347184fb3ab6003f70465")
    version("2022.3.0", sha256="af126157a4dae39df81e8931fbc36591f91da0c6744954fb0dd3f3c0ebdf91e3")
    version("2022.2.0", sha256="4611d0f7e41e5bc9dac3009070e0ad37da87a42f6def75b4813c06f7e404a738")
    version("2022.11.0", sha256="10c5ac283a4f5b67ffad6d1f25ff7ee026142750c5c5dc868746cd904f617c33")
    version("2022.10.0", sha256="e8deb80f20bd0b2059141b874fdb9d6aeb8cce35312ea5f2c02b225a78a00406")
    version("2022.1.0", sha256="6bafc1f6b4e935ea59512c0f38d5cb9c299dbbfe738e40c3d1de8f67b4ee1fd4")
    version("2021.9.0", sha256="9f80fccea6870d4ff65dae77bad01a818320cbcc3d8c2b4b0695341e1343c92e")
    version("2021.8.1", sha256="5eac19361889e743bf2ea702c7cd0d82c09ea0f46af12872febce892b2139e7f")
    version("2021.8.0", sha256="3b70a2305d549383e39a579ea9692ea8757ded67759ea0ca6d1eb5de67b6dfdd")
    version("2021.7.0", sha256="293294ec8ed08605617db440e3a50229a413dc16dcf32c948fae8cbd9b02ae96")
    version("2021.6.1", sha256="4cf46d52c7f7b0fc240d3a1e2cd0d58b72d9f6de09fe7ef212a43aa20b89932c")
    version("2021.6.0", sha256="53790061e220713918602c1f110e6a84d6e3e22aaba27b8e134cc56a3ab6284c")
    version("2021.5.0", sha256="70425530814c682dc4f7cdbda1f2930ad832dbf1bee341b5c90511c54cc12690")
    version("2021.4.0", sha256="bd2c610a8419f3137bae18c138fc22281c2a3796812f854334974903f35962c5")
    version("2021.11.1", sha256="1a9ea7596663cda3a5dc6802f11eb468b397de35a8793750e9a98c65abd1a114")
    version("2021.11.0", sha256="3c23eac1fa5b685c9d507950b24f75929e8bcd1ea98b9a95cf2a9cb66ee6c9f5")
    version("2021.10.1", sha256="493ae25053e5262552a247a9f1c3a2c8fbcd20f5907fce63a749126ba58fe05e")
    version("2021.10.0", sha256="99274c98fe5bea9bbde78190c41adbd1b1208722cb2ad48677a68f8473f0395d")
    version("0.5.2", sha256="87e5210415db17b9de18c77bcfc4a301570cc9030ee112b77dc47ab82426bae1")

    depends_on("py-setuptools", type="build")
    depends_on("py-aiobotocore@2.5.4:2", when="@2024:", type=("build", "run"))
    depends_on("py-aiobotocore@2.4", when="@2022", type=("build", "run"))
    depends_on("py-aiobotocore@1.0.1:", when="@:0", type=("build", "run"))
    depends_on("py-fsspec@2024.2.0", when="@2024.2.0", type=("build", "run"))
    depends_on("py-fsspec@2022.11.0", when="@2022.11.0", type=("build", "run"))
    depends_on("py-fsspec@0.8.0:", when="@0", type=("build", "run"))
    depends_on("py-aiohttp", when="@2022:", type=("build", "run"))
