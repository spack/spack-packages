# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.adaptivecpp.package import Adaptivecpp

from spack.package import *


class Hipsycl(Adaptivecpp):
    """hipSYCL, the former name of AdaptiveCpp.

    This package has been renamed to ``adaptivecpp`` to match the upstream name.
    It is kept as a deprecated alias for existing specs that reference
    ``hipsycl``; use ``adaptivecpp`` for new work.
    """

    # Redeclare every version as deprecated, so that one added only to
    # adaptivecpp cannot appear here without deprecated=True
    for v, vargs in Adaptivecpp.versions.items():
        version(str(v), **dict(vargs, deprecated=True))
