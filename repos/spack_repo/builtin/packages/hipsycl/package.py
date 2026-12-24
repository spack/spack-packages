# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.adaptivecpp.package import Adaptivecpp

from spack.package import *


class Hipsycl(Adaptivecpp):
    """hipSYCL, the former name of AdaptiveCpp.

    This package has been renamed to ``adaptivecpp`` to match the upstream name.
    It is kept as an alias, so that the packages that depend on ``hipsycl`` keep
    working; use ``adaptivecpp`` for new work.
    """
