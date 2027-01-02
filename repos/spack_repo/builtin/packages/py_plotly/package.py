# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPlotly(PythonPackage):
    """An interactive, browser-based graphing library for Python"""

    homepage = "https://plot.ly/python/"
    pypi = "plotly/plotly-2.2.0.tar.gz"
    git = "https://github.com/plotly/plotly.py.git"

    maintainers("meyersbs")

    license("MIT")

    version("7.3.0", sha256="5e7383be226e870a05d0fded519221073d4c28576fe798cf9b8dd209150924d6")
    version("7.1.0", sha256="f860166a4a3d78c69cb1f4a15f28a5c8283eade98a282a698f3bb853a449ace5")
    version("6.9.0", sha256="967ad33e8c704fed051800d11d985eb206a9c795c14206b30a6f463ed9c67d0d")
    version("6.7.0", sha256="45eea0ff27e2a23ccd62776f77eb43aa1ca03df4192b76036e380bb479b892c6")
    version("6.3.0", sha256="8840a184d18ccae0f9189c2b9a2943923fd5cae7717b723f36eef78f444e5a73")
    version("5.20.0", sha256="bf901c805d22032cfa534b2ff7c5aa6b0659e037f19ec1e0cca7f585918b5c89")
    version("5.19.0", sha256="5ea91a56571292ade3e3bc9bf712eba0b95a1fb0a941375d978cc79432e055f4")
    version("5.18.0", sha256="360a31e6fbb49d12b007036eb6929521343d6bee2236f8459915821baefa2cbb")
    version("5.17.0", sha256="290d796bf7bab87aad184fe24b86096234c4c95dcca6ecbca02d02bdf17d3d97")
    version("5.16.1", sha256="295ac25edeb18c893abb71dcadcea075b78fd6fdf07cee4217a4e1009667925b")
    version("5.15.0", sha256="822eabe53997d5ebf23c77e1d1fcbf3bb6aa745eb05d532afd4b6f9a2e2ab02f")
    version("5.14.1", sha256="bcac86d7fcba3eff7260c1eddc36ca34dae2aded10a0709808446565e0e53b93")
    version("5.2.2", sha256="809f0674a7991daaf4f287964d617d24e9fa44463acd5a5352ebd874cfd98b07")
    version("2.2.0", sha256="ca668911ffb4d11fed6d7fbb12236f8ecc6a7209db192326bcb64bdb41451a58")

    depends_on("python@3.8:", when="@5.19.0:", type=("build", "run"))
    depends_on("python@3.10:", when="@7.2:", type=("build", "run"))
    depends_on("python@3.6:3.11", when="@5.2.2:5.18.0", type=("build", "run"))
    # collections.MutableSequence moved to collections.abc.MutableSequence
    depends_on("python@:3.9", when="@2", type=("build", "run"))

    depends_on("py-setuptools@61:", when="@6.1:6.6", type="build")
    depends_on("py-setuptools@40.8.0:", when="@5.14.1:6.6", type="build")
    depends_on("py-setuptools", when="@:6.6", type="build")
    depends_on("py-hatch", when="@6.1:6.6", type="build")
    # upper bound conflicts with py-setuptool@:60 in py-jupyter-packaging@0.10
    depends_on("py-jupyter-packaging@0.10.0:", when="@6.1:6.6", type="build")
    depends_on("py-hatchling@1.26:", when="@6.7:", type="build")

    depends_on("py-narwhals@1.15.1:", when="@6:", type=("build", "run"))
    depends_on("py-packaging", when="@5.14.1:", type=("build", "run"))

    # Historical dependencies
    depends_on("py-jupyterlab@3", when="@5:6.0.0", type="build")

    depends_on("py-tenacity@6.2.0:", when="@5.2.2:5", type=("build", "run"))
    depends_on("py-six", when="@:5.2.2", type=("build", "run"))

    depends_on("py-pytz", when="@:2.2.0", type=("build", "run"))
    depends_on("py-decorator@4.0.6:", when="@:2.2.0", type=("build", "run"))
    depends_on("py-nbformat@4.2.0:", when="@:2.2.0", type=("build", "run"))
    depends_on("py-requests", when="@:2.2.0", type=("build", "run"))
