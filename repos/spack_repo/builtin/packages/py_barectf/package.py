# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBarectf(PythonPackage):
    """barectf (from bare metal and CTF) is a generator of
    tracer which produces CTF data streams."""

    pypi = "barectf/barectf-3.1.2.tar.gz"

    license("MIT")

    version("3.1.2", sha256="d4d626b22a33b7d9bc9ac033bba8893890aba0ee1011c9e78429a67296c09e1c")

    depends_on("py-poetry-core", type="build")

    with default_args(type=("build", "run")):
        # pyproject.toml has upper bounds for major versions, which are not required
        depends_on("py-termcolor@1.1:")
        depends_on("py-pyyaml@5.3:")
        depends_on("py-jsonschema@3.2:")
        depends_on("py-jinja2@3:")

    patch("fix-pkg-resources.patch", when="@3.1.2")
