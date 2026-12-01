# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFlaskCors(PythonPackage):
    """A Flask extension for handling Cross Origin Resource Sharing (CORS),
    making cross-origin AJAX possible.
    """

    homepage = "https://flask-cors.corydolphin.com/en/latest/index.html"
    pypi = "Flask-Cors/Flask-Cors-3.0.10.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "6.0.5",
        sha256="30c5031552cd59f620ac0c8211dac45b345d3b2df310e7721879e4f46ef9c601",
        url="https://files.pythonhosted.org/packages/source/f/flask-cors/flask_cors-6.0.5.tar.gz",
    )
    version(
        "4.0.0",
        sha256="f268522fcb2f73e2ecdde1ef45e2fd5c71cc48fe03cffb4b441c6d1b40684eb0",
        deprecated=True,
    )
    version(
        "3.0.10",
        sha256="b60839393f3b84a0f3746f6cdca56c1ad7426aa738b70d6c61375857823181de",
        deprecated=True,
    )

    depends_on("python@3.9:3", when="@5.0.1:", type=("build", "run"))
    depends_on("py-setuptools@64:", when="@6.0.3:", type="build")
    depends_on("py-setuptools-scm@8:", when="@6.0.3:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-flask@0.9:", type=("build", "run"))
    depends_on("py-werkzeug@0.7:", when="@5.0.1:", type=("build", "run"))
    depends_on("py-typing-extensions@4.6:", when="@6.0.4: ^python@:3.10", type=("build", "run"))
    depends_on("py-six", when="@:5.0.0", type=("build", "run"))
