# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCfUnits(PythonPackage):
    """Units of measure as required by the Climate and Forecast (CF)
    metadata conventions.
    """

    homepage = "https://scitools.org.uk"
    pypi = "cf-units/cf-units-2.1.1.tar.gz"
    git = "https://github.com/SciTools/cf-units.git"

    license("LGPL-3.0-only", when="@:2")
    license("BSD-3-Clause", when="@3:")

    version("master", branch="master")
    version("3.3.1", sha256="84339f582994ae32ca5c472075c1e603a89f6c6f5a96cc1031bb5da700a14f3a")
    version("2.1.4", sha256="25f81ad994af30713ee8f5ef18ffddd83c6ec1ac308e1bd89d45de9d2e0f1c31")
    version("2.1.1", sha256="fa0ef8efd84546e61088aa23e76ebbaf7043167dc3a7f35f34549c234b543530")

    depends_on("c", type="build")  # generated

    depends_on("python@3:", type=("build", "run"), when="@:2")
    depends_on("python@3.11:", type=("build", "link", "run"), when="@3:")
    depends_on("py-setuptools", type="build", when="@:2")
    depends_on("py-setuptools@77.0.3:", type="build", when="@3:")
    depends_on("py-setuptools-scm@8:", type="build", when="@3:")
    depends_on("py-six", type=("build", "run"), when="@:2")
    depends_on("py-cftime", type=("build", "run"), when="@:2")
    depends_on("py-cftime@1.2:", type=("build", "run"), when="@3:")
    depends_on("py-cython", type=("build", "run"), when="@:2")
    depends_on("py-cython@3:", type="build", when="@3:")
    depends_on("py-numpy", type=("build", "run"), when="@:2")
    depends_on("py-numpy", type=("build", "link", "run"), when="@3:")
    depends_on("py-antlr4-python3-runtime", type=("build", "run"), when="@:2")
    depends_on("py-pytest-runner", type="build", when="@:2")
    depends_on("py-jinja2", type=("build", "run"), when="@3:")
    depends_on("udunits")

    def url_for_version(self, version):
        name = "cf_units" if version >= Version("3") else "cf-units"
        return f"https://files.pythonhosted.org/packages/source/c/cf-units/{name}-{version}.tar.gz"

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("@3:"):
            udunits = self.spec["udunits"].prefix
            env.set("UDUNITS2_INCDIR", udunits.include)
            env.set("UDUNITS2_LIBDIR", udunits.lib)
            # Bundle udunits' XML unit database into the package
            # (cf_units/etc/share) so cf-units finds it from any prefix or view.
            env.set("UDUNITS2_XML_PATH", join_path(udunits.share, "udunits", "udunits2.xml"))
