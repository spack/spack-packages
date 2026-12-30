# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import random

from spack_repo.builtin.build_systems.bundle import BundlePackage

from spack.package import *

DEFAULT_RANDOM = None


def default_random():
    global DEFAULT_RANDOM
    if DEFAULT_RANDOM is None:
        DEFAULT_RANDOM = str(random.randint(0, 1000))

    return str(DEFAULT_RANDOM)


class Churn(BundlePackage):
    """This is a testing package for use in CI to force pipelines to run re-build jobs.

    Note: This package requires that the builtin repo is also in the python path
    """

    homepage = "https://www.spack.io"

    maintainers("kwryankrattiger")

    # This package has the same license as Spack
    license("Apache-2.0 OR MIT")

    version("0.1.0")

    variant(
        "random",
        default=default_random(),
        values=(default_random(), "none"),
        multi=False,
        description="A variant that churns everytime the package is run.",
    )

    def install(self, *args):
        return
