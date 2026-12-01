# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libevdev(AutotoolsPackage):
    """libevdev is a wrapper library for evdev devices. it moves the common
    tasks when dealing with evdev devices into a library and provides a
    library interface to the callers, thus avoiding erroneous ioctls, etc."""

    homepage = "https://cgit.freedesktop.org/libevdev"
    url = "https://www.freedesktop.org/software/libevdev/libevdev-1.14.0.tar.xz"

    maintainers("robertexternbrink")

    license("MIT")

    version("1.14.0", sha256="5a0966c7110648665983848bad696c7acba614a2160d2865d535397101007332")
    version("1.5.4", sha256="11fe76d62cc76fbc9dbf8e94696a80eee63780139161e5cf54c55ec21a8173a4")
    version("1.5.3", sha256="6dd58044c35eb30e97efe0e2f388d77bd3c64036c7780171f70ddb67004e62d3")
    version("1.5.2", sha256="5ee2163656a61f5703cb5c08a05c9471ffb7b640bfbe2c55194ea50d908f629b")
    version("1.5.1", sha256="17630821a57e6e3f02e01ade836f24068df9bd530067091152b0d468c3a86f40")
    version("1.5.0", sha256="8c80cbc4b0a0b0c347867c6d03a5ef58a64b0dec52d0c725e279226c9ab442fc")

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
