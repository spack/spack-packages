# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPandas(PythonPackage):
    """pandas is a fast, powerful, flexible and easy to use open source
    data analysis and manipulation tool, built on top of the Python
    programming language."""

    homepage = "https://pandas.pydata.org/"
    pypi = "pandas/pandas-1.2.0.tar.gz"

    skip_modules = ["pandas.tests", "pandas.core._numba.kernels"]
    with when("~plot"):
        skip_modules.append("pandas.plotting._matplotlib")

    license("Apache-2.0")
    maintainers("adamjstewart", "rgommers")

    tags = ["e4s"]

    version("3.1.2", sha256="66c6613dbc2b5e47c1e716d8b74e78849e19ec8ef61b60d4752e725bf61e758b")
    version("3.1.1", sha256="05fed3e3b7c99b226f160e29d7d6cb7ef39638c758cbfe42b3f24ba34f04b859")
    version("3.1.0", sha256="ecb9b2d8a817b1e1ba1fdb90c0abe9eab31b4fdf2562b7a56b86ac66ace17e49")
    version("3.0.6", sha256="66b07ef7315a31bfe1089cd3d71a7de781c9dca986762d0b4fe7c0ef17465d10")
    version("3.0.5", sha256="dca3734d6ab7c906e6730f0788b0a1dbb9f2467731f9711f77995c8e9d62d712")
    version("3.0.4", sha256="62f6062586d159663825f06e70ef49cd1572d45824cb63a9559f3ffd1d0d2a20")
    version("3.0.3", sha256="696a4a00a2a2a35d4e5deb3fc946641b96c944f02230e4f76137fe35d806c4fc")
    version("3.0.2", sha256="f4753e73e34c8d83221ba58f232433fca2748be8b18dbca02d242ed153945043")
    version("3.0.1", sha256="4186a699674af418f655dbd420ed87f50d56b4cd6603784279d9eef6627823c8")
    version("3.0.0", sha256="0facf7e87d38f721f0af46fe70d97373a37701b1c09f7ed7aeeb292ade5c050f")
    version("2.3.3", sha256="e05e1af93b977f7eafa636d043f9f94c7ee3ac81af99c13508215942e64c993b")
    version("2.3.2", sha256="ab7b58f8f82706890924ccdfb5f48002b83d2b5a3845976a9fb705d36c34dcdb")
    version("2.3.1", sha256="0a95b9ac964fe83ce317827f80304d37388ea77616b1425f0ae41c9d2d0d7bb2")
    version("2.3.0", sha256="34600ab34ebf1131a7613a260a61dbe8b62c188ec0ea4c296da7c9a06b004133")
    version("2.2.3", sha256="4f18ba62b61d7e192368b84517265a99b4d7ee8912f8708660fb4a366cc82667")
    version("2.2.2", sha256="9e79019aba43cb4fda9e4d983f8e88ca0373adbb697ae9c6c43093218de28b54")
    version("2.2.1", sha256="0ab90f87093c13f3e8fa45b48ba9f39181046e8f3317d3aadb2fffbb1b978572")
    version("2.2.0", sha256="30b83f7c3eb217fb4d1b494a57a2fda5444f17834f5df2de6b2ffff68dc3c8e2")
    version("2.1.4", sha256="fcb68203c833cc735321512e13861358079a96c174a61f5116a1de89c58c0ef7")
    version("2.1.3", sha256="22929f84bca106921917eb73c1521317ddd0a4c71b395bcf767a106e3494209f")
    version("2.1.2", sha256="52897edc2774d2779fbeb6880d2cfb305daa0b1a29c16b91f531a18918a6e0f3")
    version("2.1.1", sha256="fecb198dc389429be557cde50a2d46da8434a17fe37d7d41ff102e3987fd947b")
    version("2.1.0", sha256="62c24c7fc59e42b775ce0679cfa7b14a5f9bfb7643cfbe708c960699e05fb918")
    version("2.0.3", sha256="c02f372a88e0d17f36d3093a644c73cfc1788e876a7c4bcb4020a77512e2043c")
    version("2.0.2", sha256="dd5476b6c3fe410ee95926873f377b856dbc4e81a9c605a0dc05aaccc6a7c6c6")
    version("2.0.1", sha256="19b8e5270da32b41ebf12f0e7165efa7024492e9513fb46fb631c5022ae5709d")
    version("2.0.0", sha256="cda9789e61b44463c1c4fe17ef755de77bcd13b09ba31c940d20f193d63a5dc8")
    version("1.5.3", sha256="74a3fd7e5a7ec052f183273dc7b0acd3a863edf7520f5d3a1765c04ffdb3b0b1")
    version("1.5.2", sha256="220b98d15cee0b2cd839a6358bd1f273d0356bf964c1a1aeb32d47db0215488b")
    version("1.5.1", sha256="249cec5f2a5b22096440bd85c33106b6102e0672204abd2d5c014106459804ee")
    version("1.5.0", sha256="3ee61b881d2f64dd90c356eb4a4a4de75376586cd3c9341c6c0fcaae18d52977")
    version("1.4.4", sha256="ab6c0d738617b675183e5f28db32b5148b694ad9bba0a40c3ea26d96b431db67")
    version("1.4.3", sha256="2ff7788468e75917574f080cd4681b27e1a7bf36461fe968b49a87b5a54d007c")
    version("1.4.2", sha256="92bc1fc585f1463ca827b45535957815b7deb218c549b7c18402c322c7549a12")
    version("1.4.1", sha256="8db93ec98ac7cb5f8ac1420c10f5e3c43533153f253fe7fb6d891cf5aa2b80d2")
    version("1.4.0", sha256="cdd76254c7f0a1583bd4e4781fb450d0ebf392e10d3f12e92c95575942e37df5")
    version("1.3.5", sha256="1e4285f5de1012de20ca46b188ccf33521bff61ba5c5ebd78b4fb28e5416a9f1")
    version("1.3.4", sha256="a2aa18d3f0b7d538e21932f637fbfe8518d085238b429e4790a35e1e44a96ffc")
    version("1.3.3", sha256="272c8cb14aa9793eada6b1ebe81994616e647b5892a370c7135efb2924b701df")
    version("1.3.2", sha256="cbcb84d63867af3411fa063af3de64902665bb5b3d40b25b2059e40603594e87")
    version("1.3.1", sha256="341935a594db24f3ff07d1b34d1d231786aa9adfa84b76eab10bf42907c8aed3")
    version("1.3.0", sha256="c554e6c9cf2d5ea1aba5979cc837b3649539ced0e18ece186f055450c86622e2")
    version("1.2.5", sha256="14abb8ea73fce8aebbb1fb44bec809163f1c55241bcc1db91c2c780e97265033")
    version("1.2.4", sha256="649ecab692fade3cbfcf967ff936496b0cfba0af00a55dfaacd82bdda5cb2279")
    version("1.2.3", sha256="df6f10b85aef7a5bb25259ad651ad1cc1d6bb09000595cab47e718cbac250b1d")
    version("1.2.2", sha256="14ed84b463e9b84c8ff9308a79b04bf591ae3122a376ee0f62c68a1bd917a773")
    version("1.2.1", sha256="5527c5475d955c0bc9689c56865aaa2a7b13c504d6c44f0aadbf57b565af5ebd")
    version("1.2.0", sha256="e03386615b970b8b41da6a68afe717626741bb2431cec993640685614c0680e4")
    version("1.1.5", sha256="f10fc41ee3c75a474d3bdf68d396f10782d013d7f67db99c0efbfd0acb99701b")
    version("1.1.4", sha256="a979d0404b135c63954dea79e6246c45dd45371a88631cdbb4877d844e6de3b6")
    version("1.1.3", sha256="babbeda2f83b0686c9ad38d93b10516e68cdcd5771007eb80a763e98aaf44613")

    variant("performance", default=True, description="Build recommended performance dependencies")
    variant("excel", when="@1.4:", default=False, description="Build with support for Excel")
    variant("parquet", when="@2:", default=False, description="Build with support for Parquet")
    variant(
        "output_formatting", when="@2:", default=False, description="Build with output formatting"
    )
    variant("pyarrow", when="@2:", default=False, description="Build with support for Pyarrow")
    variant("fss", when="@2:", default=False, description="Build with support for FSSpec")
    variant("aws", when="@2:", default=False, description="Build with support for S3FS")
    variant("hdf5", when="@2:", default=False, description="Build with support for HDF5")
    variant("mysql", when="@2:", default=False, description="Build with support for MySQL")
    variant("html", when="@2:", default=False, description="Build with support for HTML")
    variant("xml", when="@2:", default=False, description="Build with support for XML")
    variant("plot", when="@2:", default=False, description="Build with support for plotting")
    variant(
        "clipboard", when="@2:", default=False, description="Build with support for Qt5 clipboard"
    )
    variant(
        "compression",
        when="@2.1:",
        default=False,
        description="Build with support for compression",
    )
    variant(
        "timezone", when="@3.0:", default=False, description="Build with support for timezones"
    )

    requires("+pyarrow", when="+parquet")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    with default_args(type="build"):
        depends_on("py-meson-python@0.19.0:", when="@3.1:")
        depends_on("py-meson-python@0.17.1:", when="@3.0:")
        depends_on("py-meson-python@0.13.1:", when="@2.1:")
        depends_on("meson@1.2.3:", when="@3.1:")
        depends_on("meson@1.2.1:", when="@2.1.1:")
        depends_on("meson@1.0.1:", when="@2.1.0")
        depends_on("py-cython@3.1.1:", when="@3.0.1:")
        depends_on("py-cython@3.0.5:3", when="@2.2:")
        depends_on("py-cython@0.29.33:2", when="@2.0:2.1")
        depends_on("py-cython@0.29.32:2", when="@1.4.4:1")
        depends_on("py-cython@0.29.30:2", when="@1.4.3")
        depends_on("py-cython@0.29.24:2", when="@1.3.4:1.4.2")
        depends_on("py-cython@0.29.21:2", when="@1.1.3:1.3.3")
        depends_on("py-versioneer+toml", when="@2:")

        # Historical dependencies
        depends_on("py-setuptools@:81", when="@:2.1.4")
        depends_on("py-setuptools@61:", when="@2.0")
        depends_on("py-setuptools@51:", when="@1.3.2:1")
        depends_on("py-setuptools@38.6:", when="@1.3.0:1.3.1")
        depends_on("py-setuptools@24.2:", when="@:1.2")

    with default_args(type=("build", "run")):
        # Based on PyPI wheel availability
        depends_on("python@3.11:", when="@3.0:")
        depends_on("python@:3.15")
        depends_on("python@:3.14", when="@:3.0.5")
        depends_on("python@:3.13", when="@:2.3.2")
        depends_on("python@:3.12", when="@:2.2.2")
        depends_on("python@:3.11", when="@:2.1.0")
        depends_on("python@:3.10", when="@:1.4")
        depends_on("python@:3.9", when="@:1.3.2")

        depends_on("py-numpy@2.0.2:", when="@3.1:")
        depends_on("py-numpy@1.26.0:", when="@3.0:")
        depends_on("py-numpy@1.22.4:", when="@2.1:")
        depends_on("py-numpy@1.20.3:", when="@1.5:")
        depends_on("py-numpy@1.18.5:", when="@1.4")
        depends_on("py-numpy@1.17.3:", when="@1.3")
        depends_on("py-numpy@1.16.5:", when="@1.2")
        depends_on("py-numpy@1.15.4:", when="@1.1")
        # https://github.com/pandas-dev/pandas/issues/55519
        depends_on("py-numpy@:1", when="@:2.2.1")
        depends_on("py-python-dateutil@2.9.0:", when="@3.1:")
        depends_on("py-python-dateutil@2.8.2:", when="@2.0:")
        depends_on("py-python-dateutil@2.8.1:", when="@1.4:")
        depends_on("py-python-dateutil@2.7.3:", when="@1.1:")
        depends_on("py-python-dateutil")
        depends_on("py-python-dateutil@:2", when="@:3.1.0")
        depends_on("py-tzdata", when="@3: platform=windows")
        depends_on("py-tzdata@2022.7:", when="@2.2:2")
        depends_on("py-tzdata@2022.1:", when="@2")

        # Historical dependencies
        depends_on("py-pytz@2020.1:", when="@1.4:2")
        depends_on("py-pytz@2017.3:", when="@1.2:2")
        depends_on("py-pytz@2017.2:", when="@:2")

    with default_args(type="run"):
        with when("+performance"):
            depends_on("py-bottleneck@1.5.0:", when="@3.1:")
            depends_on("py-bottleneck@1.4.2:", when="@3.0:")
            depends_on("py-bottleneck@1.3.6:", when="@2.2:")
            depends_on("py-bottleneck@1.3.4:", when="@2.1:")
            depends_on("py-bottleneck@1.3.2:", when="@1.5:")
            depends_on("py-bottleneck@1.3.1:", when="@1.4:")
            depends_on("py-bottleneck@1.2.1:", when="@0.25:")
            depends_on("py-numba@0.61.2:", when="@3.1:")
            depends_on("py-numba@0.60.0:", when="@3.0:")
            depends_on("py-numba@0.56.4:", when="@2.2:")
            depends_on("py-numba@0.55.2:", when="@2.1:")
            depends_on("py-numba@0.53.1:", when="@2.0:")
            depends_on("py-numexpr@2.11.0:", when="@3.1:")
            depends_on("py-numexpr@2.10.2:", when="@3.0:")
            depends_on("py-numexpr@2.8.4:", when="@2.2:")
            depends_on("py-numexpr@2.8.0:", when="@2.1:")
            depends_on("py-numexpr@2.7.3:", when="@1.5:")
            depends_on("py-numexpr@2.7.1:", when="@1.4:")
            depends_on("py-numexpr@2.7.0:", when="@1.3:")
            depends_on("py-numexpr@2.6.8:", when="@1.2:")
            depends_on("py-numexpr@2.6.2:", when="@0.25:")

        with when("+excel"):
            # Excel dependencies for 1.4+ (not coded up for earlier versions)
            depends_on("py-odfpy@1.4.1:", when="@2.0:")
            depends_on("py-openpyxl@3.1.5:", when="@3.0:")
            depends_on("py-openpyxl@3.1:", when="@2.2:")
            depends_on("py-openpyxl@3.0.10:", when="@2.1:")
            depends_on("py-openpyxl@3.0.7:", when="@1.5:")
            depends_on("py-openpyxl@3.0.3:", when="@1.4:")
            depends_on("py-python-calamine@0.4.0:", when="@3.1:")
            depends_on("py-python-calamine@0.3.0:", when="@3.0:")
            depends_on("py-python-calamine@0.1.7:", when="@2.2:")
            depends_on("py-pyxlsb@1.0.10:", when="@2.2:")
            depends_on("py-pyxlsb@1.0.9:", when="@2.1:")
            depends_on("py-pyxlsb@1.0.8:", when="@1.5:")
            depends_on("py-pyxlsb@1.0.6:", when="@1.4:")
            depends_on("py-xlrd@2.0.2:", when="@3.1:")
            depends_on("py-xlrd@2.0.1:", when="@2.2:")
            depends_on("py-xlrd@2.0.1:", when="@1.4:")
            depends_on("py-xlwt@1.3.0:", when="@1.4:1.5")
            depends_on("py-xlsxwriter@3.2.5:", when="@3.1:")
            depends_on("py-xlsxwriter@3.2.0:", when="@3.0:")
            depends_on("py-xlsxwriter@3.0.5:", when="@2.2:")
            depends_on("py-xlsxwriter@3.0.3:", when="@2.1:")
            depends_on("py-xlsxwriter@1.4.3:", when="@1.5:")
            depends_on("py-xlsxwriter@1.2.2:", when="@1.4:")

        with when("+parquet"):
            depends_on("arrow+parquet")

        with when("+output_formatting"):
            depends_on("py-jinja2@3.1.6:", when="@3.1:")
            depends_on("py-jinja2@3.1.5:", when="@3.0:")
            depends_on("py-jinja2@3.1.2:", when="@2.1.0:")
            depends_on("py-jinja2@3.0.0:")
            depends_on("py-tabulate@0.9.0:", when="@2.2:")
            depends_on("py-tabulate@0.8.10:", when="@2.1.0:")
            depends_on("py-tabulate@0.8.9:")

        with when("+pyarrow"):
            depends_on("py-pyarrow@16.0.0:", when="@3.1:")
            depends_on("py-pyarrow@13.0.0:", when="@3.0:")
            depends_on("py-pyarrow@10.0.1:", when="@2.2:")
            depends_on("py-pyarrow@7.0.0:")

        with when("+fss"):
            depends_on("py-fsspec@2025.7.0:", when="@3.1:")
            depends_on("py-fsspec@2024.10.0:", when="@3.0:")
            depends_on("py-fsspec@2022.11.0:", when="@2.2:")
            depends_on("py-fsspec@2022.5.0:", when="@2.1:")
            depends_on("py-fsspec@2021.7.0:")

        with when("+aws"):
            depends_on("py-s3fs@2025.7.0:", when="@3.1:")
            depends_on("py-s3fs@2024.10.0:", when="@3.0:")
            depends_on("py-s3fs@2022.11.0:", when="@2.2:")
            depends_on("py-s3fs@2022.5.0:", when="@2.1:")
            depends_on("py-s3fs@2021.8.0:")

        with when("+hdf5"):
            depends_on("py-tables@3.10.2:", when="@3.1:")
            depends_on("py-tables@3.10.1:", when="@3.0:")
            depends_on("py-tables@3.8.0:", when="@2.2:")
            depends_on("py-tables@3.7.0:", when="@2.1:")
            depends_on("py-tables@3.6.1:")

        with when("+mysql"):
            depends_on("py-sqlalchemy@2.0.42:", when="@3.0:")
            depends_on("py-sqlalchemy@2.0.36:", when="@3.0:")
            depends_on("py-sqlalchemy@2.0.0:", when="@2.2:")
            depends_on("py-sqlalchemy@1.4.36:", when="@2.1:")
            depends_on("py-sqlalchemy@1.4.16:")
            depends_on("py-pymysql@1.1.1:", when="@3.0:")
            depends_on("py-pymysql@1.0.2:")

        with when("+html"):
            depends_on("py-beautifulsoup4@4.13.4:", when="@3.1:")
            depends_on("py-beautifulsoup4@4.12.3:", when="@3.0:")
            depends_on("py-beautifulsoup4@4.11.2:", when="@2.2:")
            depends_on("py-beautifulsoup4@4.11.1:", when="@2.1:")
            depends_on("py-beautifulsoup4@4.9.3:")
            depends_on("py-html5lib@1.1:")

        for dep in ("+html", "+xml"):
            with when(dep):
                depends_on("py-lxml@6.0.0:", when="@3.1:")
                depends_on("py-lxml@5.3.0:", when="@3.0:")
                depends_on("py-lxml@4.9.2:", when="@2.2:")
                depends_on("py-lxml@4.8.0:", when="@2.1:")
                depends_on("py-lxml@4.6.3:")

        with when("+plot"):
            depends_on("py-matplotlib@3.10.5:", when="@3.1:")
            depends_on("py-matplotlib@3.9.3:", when="@3.0:")
            depends_on("py-matplotlib@3.6.3:", when="@2.2:")
            depends_on("py-matplotlib@3.6.1:")

        with when("+clipboard"):
            depends_on("py-pyqt5@5.15.11:", when="@3.1:")
            depends_on("py-pyqt5@5.15.9:", when="@2.2:")
            depends_on("py-pyqt5@5.15.9:", when="@2.2:")
            depends_on("py-pyqt5@5.15.6:", when="@2.1:")
            depends_on("py-pyqt5@5.15.1:")
            depends_on("py-qtpy@2.4.3:", when="@3.1:")
            depends_on("py-qtpy@2.4.2:", when="@3.0:")
            depends_on("py-qtpy@2.3.0:", when="@2.2:")
            depends_on("py-qtpy@2.2.0:")

        with when("+compression"):
            depends_on("py-zstandard@0.23.0:", when="@3.0:")
            depends_on("py-zstandard@0.19.0:", when="@2.2:")
            depends_on("py-zstandard@0.17.0:")

        with when("+timezone"):
            depends_on("py-pytz@2020.1:", when="@3.1:")
            depends_on("py-pytz@2024.2:")

    conflicts("py-numexpr@2.14.1")
