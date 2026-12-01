# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGevent(PythonPackage):
    """gevent is a coroutine-based Python networking library."""

    homepage = "https://www.gevent.org"
    pypi = "gevent/gevent-23.7.0.tar.gz"
    git = "https://github.com/gevent/gevent.git"

    maintainers("robertexternbrink")

    license("MIT")

    version("26.9.0", sha256="4dd4703d71737a456c1c9df5cd43a82934e5b10c87549caa02495f487d1ef0b1")
    version("26.8.0", sha256="96039f41bbde6dcd72559e5ffbd408a04f46774b47d991d4cf032da8fa79e5a0")
    version("26.5.0", sha256="1655eb04c1e20d71b2aa4a3c7528162dd58ff6cc46a037af1f01f534c80fefba")
    version("26.4.0", sha256="288d03addfccf0d1c67268358b6759b04392bf3bc35d26f3d9a45c82899c292d")
    version("25.5.1", sha256="582c948fa9a23188b890d0bc130734a506d039a2e5ad87dae276a456cc683e61")
    version("24.11.1", sha256="8bd1419114e9e4a3ed33a5bad766afff9a3cf765cb440a582a1b3a9bc80c1aca")
    version("24.10.3", sha256="aa7ee1bd5cabb2b7ef35105f863b386c8d5e332f754b60cfc354148bd70d35d1")
    version("24.2.1", sha256="432fc76f680acf7cf188c2ee0f5d3ab73b63c1f03114c7cd8a34cebbe5aa2056")
    version("23.7.0", sha256="d0d3630674c1b344b256a298ab1ff43220f840b12af768131b5d74e485924237")
    version("21.12.0", sha256="f48b64578c367b91fa793bf8eaaaf4995cb93c8bc45860e473bf868070ad094e")
    version("21.8.0", sha256="43e93e1a4738c922a2416baf33f0afb0a20b22d3dba886720bc037cd02a98575")
    version("1.5.0", sha256="b2814258e3b3fb32786bb73af271ad31f51e1ac01f33b37426b66cb8491b4c29")

    with default_args(type="build"):
        depends_on("c")
        depends_on("gmake")

        depends_on("py-setuptools@40.8:", when="@1.5:")
        depends_on("py-setuptools@24.2:", when="@:1.4")
        # https://github.com/gevent/gevent/commit/2a9cdcd19702154039aa0f074ee3cb11f63c239e
        depends_on("py-setuptools@:80", when="@:26.4")
        depends_on("py-cython@3.2.4:", when="@26.5:")
        depends_on("py-cython@3.2.1:", when="@26:")
        depends_on("py-cython@3.0.11:", when="@24.10.1:")
        depends_on("py-cython@3.0.8:", when="@24.2.1:")
        depends_on("py-cython@3.0.2:", when="@23.9.0:")
        depends_on("py-cython@3:", when="@20.5.1:")
        depends_on("py-cython@0.29.14:", when="@1.5:")
        # https://github.com/gevent/gevent/issues/2076
        depends_on("py-cython@:3.0", when="@:24.10.3")
        # https://github.com/gevent/gevent/issues/1599
        depends_on("py-cython@:2", when="@:20.5.0")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:", when="@26.8:")
        depends_on("python@3.9:", when="@24.10.1:")
        depends_on("python@3.8:", when="@23.7.0:")
        depends_on("python@:3.10", when="@:21.12")

        depends_on("py-cffi@2.1.1:", when="@26.8:")
        depends_on("py-cffi@1.17.1:", when="@24.10.1:")
        depends_on("py-cffi@1.12.3:")
        depends_on("py-greenlet@3.2.2:", when="@25.5.1:")
        depends_on("py-greenlet@3.0.3:", when="@24.2.1:")
        depends_on("py-greenlet@3:", when="@23.7: ^python@3.12:")
        depends_on("py-greenlet@2:", when="@22.10.2: ^python@:3.11")
        depends_on("py-greenlet@1.1:1", when="@21.8:21.12.0")
        depends_on("py-greenlet@0.4.17:1", when="@20.12:21.1.2")
        depends_on("py-greenlet@0.4.14:")
        depends_on("py-zope-event", when="@20.5.1:")
        depends_on("py-zope-interface", when="@20.5.1:")

        # Historical dependencies
        depends_on("py-setuptools@40.8:", when="@20.5.1:23")
        depends_on("py-setuptools", when="@:23")

    # Deprecated compiler options. upstream PR: https://github.com/gevent/gevent/pull/1896
    patch("icc.patch", when="@:21.12.0 %intel")

    # https://github.com/gevent/gevent/issues/2031
    patch("cython.patch", when="@:24.2.1^py-cython@3.0.10:3.0.11")

    @run_before("install")
    def recythonize(self):
        # Clean pre-generated cython files -- we've seen issues with Python 3.8 due to
        # an old cython that was used to generate the C sources.
        # On top of that, they specify a prerequisite on a file in cython's prefix,
        # meaning that cython runs again depending on whether it was installed before e.g.
        # 2020... So, just clean and re-run from scratch instead.
        python("setup.py", "clean")

    def flag_handler(self, name, flags):
        if name == "cflags":
            if self.spec.satisfies("%oneapi@2023:"):
                flags.append("-Wno-error=incompatible-function-pointer-types")
            if self.spec.satisfies("%oneapi") or self.spec.satisfies("%intel"):
                flags.append("-we147")
        return (flags, None, None)
