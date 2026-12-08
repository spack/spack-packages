# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFenicsFfcx(PythonPackage):
    """Next generation FEniCS Form Compiler"""

    homepage = "https://github.com/FEniCS/ffcx"
    url = "https://github.com/FEniCS/ffcx/archive/v0.1.0.tar.gz"
    git = "https://github.com/FEniCS/ffcx.git"
    maintainers("chrisrichardson", "garth-wells", "jhale")

    license("LGPL-3.0-or-later")

    version("main", branch="main", no_cache=True)
    version("0.11.0", sha256="7df1c086c0398b72343a5f047c7e6aa17ea05f1ba123e3e0ca858d6a133b13bd")
    version(
        "0.10.1.post0", sha256="91e15e2586390d0a0b0e9993d63b47b7ae9657e5141fc30271291ea1a2d55d5e"
    )
    version("0.9.0", sha256="afa517272a3d2249f513cb711c50b77cf8368dd0b8f5ea4b759142229204a448")
    with default_args(deprecated=True):
        version("0.8.0", sha256="8a854782dbd119ec1c23c4522a2134d5281e7f1bd2f37d64489f75da055282e3")

    depends_on("python@3.11:", when="@0.11:", type=("build", "run"))
    depends_on("python@3.10:", when="@0.10:", type=("build", "run"))
    depends_on("python@3.9:", when="@0.8:", type=("build", "run"))
    depends_on("py-setuptools@77:", when="@0.11:", type="build")
    depends_on("py-setuptools@62:", type="build")

    # CFFI is required at runtime for JIT support
    depends_on("py-cffi", type=("build", "run"))
    depends_on("py-numpy@1.21:", type=("build", "run"))

    depends_on("py-fenics-ufl@main", type=("build", "run"), when="@main")
    depends_on("py-fenics-ufl@2026.1", type=("build", "run"), when="@0.11")
    depends_on("py-fenics-ufl@2025.2", type=("build", "run"), when="@0.10")
    depends_on("py-fenics-ufl@2024.2", type=("build", "run"), when="@0.9")
    depends_on("py-fenics-ufl@2024.1", type=("build", "run"), when="@0.8")

    depends_on("py-fenics-basix@main", type=("build", "run"), when="@main")
    depends_on("py-fenics-basix@0.11", type=("build", "run"), when="@0.11")
    depends_on("py-fenics-basix@0.10", type=("build", "run"), when="@0.10")
    depends_on("py-fenics-basix@0.9", type=("build", "run"), when="@0.9")
    depends_on("py-fenics-basix@0.8", type=("build", "run"), when="@0.8")

    depends_on("py-pytest@6:", type="test")
    depends_on("py-pytest-xdist", type="test")
    depends_on("py-sympy", type="test")
    depends_on("py-numba", type="test")

    import_modules = ("ffcx",)
    # Spack's install-time import check (test_imports) runs without the
    # install prefix on PYTHONPATH, so it cannot find the package.
    # check_install imports the installed package instead, and
    # test_imports still runs as a stand-alone test.
    install_time_test_callbacks = ()

    def installed_module_env(self):
        """Environment that makes the just-installed modules importable.

        Spack does not put the prefix on PYTHONPATH at build time, so install
        tests would import the staged sources instead. Reuse the run-time hook
        of python (or python-venv), which now has the installed files to find.
        """
        env = EnvironmentModifications()
        self.python_spec.package.setup_dependent_run_environment(env, self.spec)
        return env

    @run_after("install")
    @on_package_attributes(run_tests=True)
    def check_install(self):
        """Run the upstream test suite against installed FFCx."""
        python = self.spec["python"].command
        python.add_default_envmod(self.installed_module_env())
        # test_cmdline.py invokes the installed 'ffcx' console script.
        entries = [join_path(self.prefix, "bin"), os.environ.get("PATH", "")]
        python.add_default_env("PATH", os.pathsep.join(e for e in entries if e))
        # The optional graph visualization test requires pygraphviz.
        args = ["-k", "not test_visualise"] if self.spec.satisfies("@0.8") else []
        with working_dir(join_path(self.stage.source_path, "test")):
            # Keep tests generating the same module on one xdist worker.
            python(
                "-m",
                "pytest",
                "-v",
                "--import-mode=append",
                "-n",
                str(make_jobs),
                "--dist",
                "loadfile",
                ".",
                *args,
            )

    @run_after("install")
    def cache_test_sources(self):
        """Cache upstream demo sources for standalone Spack tests."""
        cache_extra_test_sources(self, "demo/Poisson1D.py")

    def test_poisson(self):
        """Compile the upstream one-dimensional Poisson form."""
        demo = join_path(self.test_suite.current_test_cache_dir, "demo", "Poisson1D.py")
        self.spec["python"].command("-m", "ffcx", demo)
