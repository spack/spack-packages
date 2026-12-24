# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class TruchasPbf(CMakePackage):
    """A spin-off of Truchas specialized for metal powder bed fusion and welding."""

    homepage = "https://gitlab.com/truchas-pbf/truchas-pbf"
    git = "ssh://git@gitlab.com/truchas-pbf/truchas-pbf.git"

    maintainers("zjibben")

    version("develop", branch="master")
    version("keyholing", branch="keyholing")
    version("26.07", tag="26.07", commit="da3afe217aae33ac4a09dbc63f6ddfcc91ba1450")
    version("26.10", tag="26.10", commit="303957bbb8609cb1b312b499ce9ef32e1582205f")
    version("26.11", tag="26.11", commit="e3a77123fba826ca699fbc9e05df731df104e3e5")
    version("26.12", tag="26.12", commit="2e2f053348f79d7662f03439e49771dcda942390")

    ### Variants #################################
    # variant("unit", default=False, description="Enable Unit Tests")
    variant("doc", default=False, description="Build Sphinx documentation")
    variant("postprocessing", default=False, description="Include postprocessing tools")
    variant("config", default=True, description="Use proved Truchas-PBF config files for cmake")

    ### Dependencies #############################
    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("fortran", type="build")  # generated

    depends_on("mpi")
    depends_on("cmake@3.21:", type="build")
    depends_on("amrex@25.02:26.04 +shared +fortran +hypre +plotfile_tools")
    depends_on("hypre@2.31:2.33 +shared")
    depends_on("petaca@23.11 +shared")
    depends_on("py-sphinx", type="build", when="+doc")
    depends_on("py-sphinx-rtd-theme", type="build", when="+doc")
    depends_on("py-yt ~astropy", when="+postprocessing")

    def cmake_args(self):
        opts = [self.define_from_variant("BUILD_HTML", "doc")]

        spec = self.spec
        if "+config" in spec:
            root = self.root_cmakelists_dir

            nag = "nag" in self.compiler.fc

            if spec.satisfies("platform=linux"):
                if nag or "%nag" in spec:
                    opts.append("-C {}/config/linux-nag.cmake".format(root))
                elif "%gcc" in spec:
                    opts.append("-C {}/config/linux-gcc.cmake".format(root))
                elif "%intel" in spec:
                    opts.append("-C {}/config/linux-intel.cmake".format(root))

            elif spec.satisfies("platform=darwin"):
                if "%apple-clang" in spec:
                    opts.append("-C {}/config/mac-gcc-clang.cmake".format(root))

        return opts
