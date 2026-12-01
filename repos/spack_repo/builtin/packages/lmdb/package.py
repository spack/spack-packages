# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Lmdb(MakefilePackage):
    """Symas LMDB is an extraordinarily fast, memory-efficient database we
    developed for the Symas OpenLDAP Project. With memory-mapped files, it
    has the read performance of a pure in-memory database while retaining
    the persistence of standard disk-based databases."""

    homepage = "https://lmdb.tech/"
    url = "https://gitlab.com/openldap/openldap/-/archive/LMDB_1.0.3/openldap-LMDB_1.0.3.tar.bz2"

    maintainers("robertexternbrink")

    license("OLDAP-2.8")

    version("1.0.3", sha256="015f482ba647e926fbddc9cea49ed59281229c12896cd18675484c36712b98bd")
    version("0.9.37", sha256="b294d8194123490f7a366e702c8ebaafa15b07fc9499989155d6ac45e172a1ab")
    version("0.9.35", sha256="98e28ab0a5c23fb2eb8ad12c12d7ad5fc5e4c3563f41d0b91e9420a075974d6f")
    version("0.9.31", sha256="c54c998c140b61a185a656711377e634ead06f0f1c8aa70cd7249fe6190e27f7")
    version("0.9.29", sha256="eef908da2444267f4785d4e70b03bd18bac1f07e15202e063917554ab8e6f3e4")
    version("0.9.24", sha256="6be94ee86a2b37dc01a3eeca7e96d1824edf46e5db48b9151981c012574f02ff")
    version("0.9.22", sha256="87c68a057f521d4dce04ea5f8f029bbe4ece4d5a51f1ed4d36a080bb3b22a61b")
    version("0.9.21", sha256="e181fc8c83db8f494490ea899fd843322a9add6daa4e181fc1da10a5e1446e2e")
    version(
        "0.9.16",
        sha256="87ef830644b9c458d9f0858cc55655ce634503b9e52b78d9c1ce367a3e1dc610",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated

    build_directory = "libraries/liblmdb"

    @property
    def build_targets(self):
        return ["CC={0}".format(spack_cc)]

    @property
    def install_targets(self):
        return ["prefix={0}".format(self.prefix), "install"]

    @run_after("install")
    def install_pkgconfig(self):
        mkdirp(self.prefix.lib.pkgconfig)

        with open(join_path(self.prefix.lib.pkgconfig, "lmdb.pc"), "w") as f:
            f.write("prefix={0}\n".format(self.prefix))
            f.write("exec_prefix=${prefix}\n")
            f.write("libdir={0}\n".format(self.prefix.lib))
            f.write("includedir={0}\n".format(self.prefix.include))
            f.write("\n")
            f.write("Name: LMDB\n")
            f.write(
                "Description: Symas LMDB is an extraordinarily fast, memory-efficient database.\n"
            )
            f.write("Version: {0}\n".format(self.spec.version))
            f.write("Cflags: -I${includedir}\n")
            f.write("Libs: -L${libdir} -llmdb\n")
