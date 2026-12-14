# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import glob
import os

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Systemd(MesonPackage):
    """systemd is a suite of basic building blocks for a Linux system.
    It provides a system and service manager that runs as PID 1 and
    starts the rest of the system."""

    homepage = "https://systemd.io/"
    url = "https://github.com/systemd/systemd/archive/refs/tags/v255.tar.gz"
    license("GPL-2.0-only")

    version("263", sha256="0749f85aab882f95d0125077682276e4b3553af9e818ac10a8e16844f46c6851")
    version("256.7", sha256="896d76ff65c88f5fd9e42f90d152b0579049158a163431dd77cdc57748b1d7b0")
    version("255", sha256="28854ffb2cb5f9e07fcbdbaf1e03a80b3462a12edeef84893ca2f37b22e4491e")

    depends_on("c", type="build")  # generated

    depends_on("meson@0.60.0:", type="build", when="@:257")
    depends_on("meson@0.62.0:", type="build", when="@258:")
    depends_on("ninja", type="build")
    depends_on("diffutils", type="build")
    depends_on("findutils", type="build")
    depends_on("py-jinja2", type="build")
    depends_on("python@3.9:", type="build", when="@260:")
    depends_on("util-linux@2.30:")  # libmount
    depends_on("util-linux@2.30:", type="run", when="@259:")  # libmount via dlopen
    depends_on("gperf")
    depends_on("libcap", when="@:258")
    depends_on("libxcrypt@4.4.0:", type=("build", "link", "run"), when="@260:")
    depends_on("pkgconfig")
    depends_on("binutils@2.35:", type="build", when="@262: %gcc")

    conflicts("%gcc@:8.4")
    conflicts("%clang@:7")
    conflicts("^glibc@:2.33", when="@260:", msg="systemd 260 and later need glibc 2.34 or later")

    def meson_args(self):
        # Setting prefix is required here because without this the installation
        # prefix would be repeated twice because of the required use of DESTDIR
        # during the install phase.
        # Similarly libdir must be set to prevent the regular prefix path from
        # influencing the placement of the installed files.
        args = [
            "-Dprefix=/",
            "-Dlibdir=/lib",
            "-Dlibidn2=disabled",
            "-Dopenssl=disabled",
            "-Dpcre2=disabled",
            "-Dinitrd=false",
            "-Dresolve=false",
            "-Defi=false",
            "-Dtpm=false",
            "-Dcreate-log-dirs=false",
            "-Dseccomp=disabled",
            "-Dselinux=disabled",
            "-Dapparmor=disabled",
            "-Dsmack=false",
            "-Dpolkit=disabled",
            "-Dima=false",
            "-Dacl=disabled",
            "-Daudit=disabled",
            "-Dblkid=disabled",
            "-Dfdisk=disabled",
            "-Dkmod=false",
            "-Dpam=disabled",
            "-Dpasswdqc=disabled",
            "-Dpwquality=disabled",
            "-Dmicrohttpd=disabled",
            "-Dlibcryptsetup=disabled",
            "-Dlibcurl=disabled",
            "-Dqrencode=disabled",
            "-Dgcrypt=disabled",
            "-Dgnutls=disabled",
            "-Dp11kit=disabled",
            "-Dlibfido2=disabled",
            "-Dtpm2=disabled",
            "-Delfutils=disabled",
            "-Dzlib=disabled",
            "-Dbzip2=disabled",
            "-Dxz=disabled",
            "-Dlz4=disabled",
            "-Dzstd=disabled",
            "-Dxkbcommon=disabled",
            "-Dbootloader=disabled",
            "-Dutmp=false",
            "-Dhibernate=false",
            "-Dldconfig=false",
            "-Denvironment-d=false",
            "-Dbinfmt=false",
            "-Dremote=disabled",
            "-Dfirstboot=false",
            "-Drandomseed=false",
            "-Dbacklight=false",
            "-Dvconsole=false",
            "-Dvmspawn=disabled",
            "-Dquotacheck=false",
            "-Dsysusers=false",
            "-Dstoragetm=false",
            "-Dtmpfiles=false",
            "-Dimportd=disabled",
            "-Dhwdb=false",
            "-Drfkill=false",
            "-Dgshadow=false",
            "-Dkmod=disabled",
            "-Dxenctrl=disabled",
            "-Drepart=disabled",  # install the...
            "-Dsysupdate=disabled",
            "-Dcoredump=false",
            "-Dpstore=false",
            "-Doomd=false",
            "-Dlogind=false",
            "-Dhostnamed=false",
            "-Dlocaled=false",
            "-Dmachined=false",
            "-Dportabled=false",
            "-Dsysext=false",
            "-Duserdb=false",
            "-Dhomed=disabled",
            "-Dnetworkd=false",
            "-Dtimedated=false",
            "-Dtimesyncd=false",
            "-Dxdg-autostart=false",
            "-Ddefault-network=false",  # install...
            "-Dnss-myhostname=false",
            "-Dnss-mymachines=disabled",
            "-Dnss-resolve=disabled",
            "-Dnss-systemd=false",
            "-Dhtml=disabled",
            "-Dtranslations=false",
            "-Dinstall-sysconfdir=false",
            "-Dkernel-install=false",
            "-Dukify=disabled",
            "-Danalyze=false",
        ]

        if self.spec.satisfies("@:257"):
            args.append("-Dnscd=false")
        else:
            args.append("-Dlibmount=enabled")
        if self.spec.satisfies("@:261"):
            args.append("-Dlibiptc=disabled")

        return args

    def install(self, spec, prefix):
        # DESTDIR is required because without it the install phase will attempt
        # to install files in the root file system by default.
        os.environ["DESTDIR"] = prefix
        with working_dir(self.build_directory):
            ninja("install")

    @run_after("install")
    def fix_pkgconfig_prefix(self):
        # DESTDIR leaves root-relative paths in the library metadata. Keep
        # the system unit and rule paths in systemd.pc and udev.pc intact.
        for pc_file in glob.glob(join_path(self.prefix.lib.pkgconfig, "lib*.pc")):
            filter_file(r"^(prefix|exec_prefix)=/$", rf"\1={self.prefix}", pc_file, backup=False)
            filter_file(r"^libdir=/lib$", f"libdir={self.prefix.lib}", pc_file, backup=False)
            filter_file(
                r"^includedir=/include$",
                f"includedir={self.prefix.include}",
                pc_file,
                backup=False,
            )

    @run_after("install")
    def symlink_internal_libs(self):
        with working_dir(self.prefix):
            # Create symlinks lib/lib*.so* -> lib/systemd/lib*.so* so that executables and
            # libraries from systemd can find its own libraries in rpaths.
            for lib_path in glob.glob("lib*/systemd/lib*.so*"):
                lib_name = os.path.basename(lib_path)
                lib_dir = os.path.dirname(os.path.dirname(lib_path))
                symlink(os.path.relpath(lib_path, lib_dir), os.path.join(lib_dir, lib_name))
