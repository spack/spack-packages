# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Notmuch(AutotoolsPackage):
    """Notmuch is a mail indexer.

    Essentially, is a very thin front end on top of xapian.
    """

    homepage = "https://notmuchmail.org/"
    url = "https://notmuchmail.org/releases/notmuch-0.23.7.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-3.0-or-later")

    version(
        "0.40",
        sha256="4b4314bbf1c2029fdf793637e6c7bb15c1b1730d22be9aa04803c98c5bbc446f",
        url="https://notmuchmail.org/releases/notmuch-0.40.tar.xz",
    )
    version("0.23.7", sha256="f11bb10d71945f6c3f16d23117afc70810aa485878e66bb4bf43cc3f08038913")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("zlib-api")
    depends_on("talloc")
    depends_on("gmime@2.6.7:2", when="@:0.23")
    depends_on("gmime@3.0.3:3", when="@0.40:")
    depends_on("xapian-core")
    depends_on("xapian-core@1.4.0:", when="@0.40:")
    depends_on("glib@2.22:", when="@0.40:")
    depends_on("pkgconfig", when="@0.40:", type="build")
    depends_on("python", when="@0.40:", type="build")
    depends_on("gnupg", when="@0.40:", type=("build", "run"))
