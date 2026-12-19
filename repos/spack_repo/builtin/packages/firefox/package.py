# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Firefox(Package):
    """Mozilla Firefox web browser (Extended Support Release)."""

    homepage = "https://www.mozilla.org/firefox/"
    url = (
        "https://archive.mozilla.org/pub/firefox/releases/"
        "153.8.0esr/source/firefox-153.8.0esr.source.tar.xz"
    )

    license("MPL-2.0", checked_by="wspear")
    maintainers("wspear")

    version(
        "153.8.0esr",
        sha256="824d5e0bbcae30825ee4ec3267d21018b01d33ac2fda50065de8c41153d4ec85",
    )

    variant("alsa", default=True, description="Enable ALSA audio support")
    variant("pulseaudio", default=True, description="Enable PulseAudio support")
    variant("dbus", default=True, description="Enable D-Bus integration")
    variant("ffmpeg", default=True, description="Enable FFmpeg runtime media decoding")
    # These libraries are tightly version-coupled to Firefox ESR branches; keep
    # opt-out variants so environments pinned to older versions can fall back to
    # Mozilla's bundled copies.
    variant("system-icu", default=True, description="Use Spack-provided icu4c")
    variant("system-vpx", default=True, description="Use Spack-provided libvpx")
    variant("system-webp", default=True, description="Use Spack-provided libwebp")

    conflicts("platform=darwin", msg="Firefox is currently only packaged for Linux")
    conflicts("platform=windows", msg="Firefox is currently only packaged for Linux")
    conflicts("%gcc@:10.0", msg="Firefox requires GCC 10.1 or newer")
    conflicts("%clang@:18", msg="Firefox requires Clang/LLVM 19 or newer")

    # Build toolchains
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    # Rust bindgen requires clang and libclang even when compiling Firefox with GCC
    depends_on("llvm@19:+clang", type="build")
    depends_on("rust@1.90:", type="build")
    depends_on("cbindgen@0.29.4:", type="build")
    depends_on("node-js@12.22.12:", type="build")
    depends_on("python@3.9:+bz2+ctypes+curses+lzma+pyexpat+sqlite3+ssl+zlib", type="build")
    depends_on("nasm@2.14:", type="build")
    depends_on("perl", type="build")
    depends_on("gmake", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("m4", type="build")
    depends_on("zip", type="build")
    depends_on("unzip", type="build")

    # GUI / X11 / Desktop integration
    depends_on("gtkplus@3.14:3")
    depends_on("glib@2.42:")
    depends_on("cairo+X+ft+fc+png")
    depends_on("pango@1.22:+X")
    depends_on("gdk-pixbuf")
    depends_on("libx11")
    depends_on("libxcb")
    depends_on("libxext")
    depends_on("libxrender")
    depends_on("libxcomposite")
    depends_on("libxdamage")
    depends_on("libxfixes")
    depends_on("libxrandr@1.4:")
    depends_on("libxi")
    depends_on("libxcursor")
    depends_on("libice")
    depends_on("libsm")
    depends_on("fontconfig@2.7:")
    depends_on("freetype")
    depends_on("gl")

    # Unbundled system libraries. libpng (requires APNG patches) and nss/nspr
    # (tightly coupled to each Gecko release) remain bundled.
    depends_on("zlib-api")
    depends_on("libffi")
    depends_on("libevent")
    depends_on("libjpeg-turbo")
    depends_on("pixman@0.40:")
    depends_on("icu4c@78.1:", when="+system-icu")
    depends_on("libwebp@1.6:+libwebpdemux", when="+system-webp")
    depends_on("libvpx@1.17:", when="+system-vpx")

    # Optional audio / desktop / media
    depends_on("alsa-lib", when="+alsa")
    depends_on("pulseaudio", when="+pulseaudio")
    depends_on("dbus", when="+dbus")
    # Firefox loads libavcodec/libavutil via dlopen at runtime rather than linking at build time
    depends_on("ffmpeg+shared", type="run", when="+ffmpeg")

    phases = ["configure", "build", "install"]

    def url_for_version(self, version):
        return (
            f"https://archive.mozilla.org/pub/firefox/releases/"
            f"{version}/source/firefox-{version}.source.tar.xz"
        )

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.set("MOZBUILD_STATE_PATH", join_path(self.stage.path, "mozbuild"))
        # Use only Firefox's vendored Python packages; avoids pip lookups and host site conflicts
        env.set("MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE", "none")
        env.set("DISABLE_TELEMETRY", "1")
        env.set("MOZ_NOSPAM", "1")
        # Release tarballs vendor Rust crates; enforce offline Cargo builds (CARGO_HOME is set
        # by the rust package's setup_dependent_build_environment).
        env.set("CARGO_NET_OFFLINE", "true")

        if self.spec.satisfies("%cxx=llvm"):
            env.append_flags("CXXFLAGS", "-Wno-deprecated-attributes")

        # Firefox installs its private shared libraries under <prefix>/lib/firefox
        env.append_flags("LDFLAGS", f"-Wl,-rpath,{self.prefix.lib.firefox}")

        if self.spec.satisfies("+ffmpeg"):
            # Embed RPATH so runtime dlopen of libavcodec resolves Spack's FFmpeg without
            # requiring LD_LIBRARY_PATH.
            env.append_flags("LDFLAGS", f"-Wl,-rpath,{self.spec['ffmpeg'].prefix.lib}")

    def configure(self, spec: Spec, prefix: Prefix) -> None:
        mozconfig_lines = [
            f"ac_add_options --prefix={prefix}",
            "ac_add_options --enable-application=browser",
            "ac_add_options --disable-bootstrap",
            "ac_add_options --enable-release",
            "ac_add_options --enable-optimize",
            "ac_add_options --disable-debug",
            "ac_add_options --disable-debug-symbols",
            "ac_add_options --disable-tests",
            "ac_add_options --disable-updater",
            "ac_add_options --disable-crashreporter",
            "ac_add_options --disable-necko-wifi",
            # Avoids requiring wasi-sdk / wasm32-wasi target for RLBox sandboxing
            "ac_add_options --without-wasm-sandboxed-libraries",
            "ac_add_options --enable-default-toolkit=cairo-gtk3-x11-only",
            "ac_add_options --with-system-zlib",
            "ac_add_options --with-system-ffi",
            "ac_add_options --with-system-libevent",
            "ac_add_options --with-system-jpeg",
            "ac_add_options --with-system-pixman",
            f"mk_add_options MOZ_OBJDIR={join_path(self.stage.path, 'objdir')}",
            f"mk_add_options MOZ_MAKE_FLAGS=-j{make_jobs}",
        ]

        if spec.satisfies("%c=llvm") and spec["llvm"].satisfies("+lld"):
            mozconfig_lines.append("ac_add_options --enable-linker=lld")

        # When compiling with Clang, bindgen.configure automatically uses CXX (and rejects
        # --with-clang-path if it differs). For non-Clang builds (e.g. GCC), point bindgen
        # explicitly at Spack's LLVM clang++ so libclang is discovered from the same prefix.
        if not spec.satisfies("%cxx=llvm"):
            clangxx = spec["llvm"].extra_attributes.get("compilers", {}).get("cxx")
            if not clangxx:
                clangxx = join_path(spec["llvm"].prefix.bin, "clang++")
            mozconfig_lines.append(f"ac_add_options --with-clang-path={clangxx}")

        mozconfig_lines.append(
            "ac_add_options --enable-alsa"
            if spec.satisfies("+alsa")
            else "ac_add_options --disable-alsa"
        )
        mozconfig_lines.append(
            "ac_add_options --enable-pulseaudio"
            if spec.satisfies("+pulseaudio")
            else "ac_add_options --disable-pulseaudio"
        )
        mozconfig_lines.append(
            "ac_add_options --enable-dbus"
            if spec.satisfies("+dbus")
            else "ac_add_options --disable-dbus"
        )
        mozconfig_lines.append(
            "ac_add_options --enable-ffmpeg"
            if spec.satisfies("+ffmpeg")
            else "ac_add_options --disable-ffmpeg"
        )
        mozconfig_lines.append(
            "ac_add_options --with-system-icu"
            if spec.satisfies("+system-icu")
            else "ac_add_options --without-system-icu"
        )
        mozconfig_lines.append(
            "ac_add_options --with-system-libvpx"
            if spec.satisfies("+system-vpx")
            else "ac_add_options --without-system-libvpx"
        )
        mozconfig_lines.append(
            "ac_add_options --with-system-webp"
            if spec.satisfies("+system-webp")
            else "ac_add_options --without-system-webp"
        )

        with open("mozconfig", "w", encoding="utf-8") as f:
            f.write("\n".join(mozconfig_lines) + "\n")

        python("./mach", "configure")

    def build(self, spec: Spec, prefix: Prefix) -> None:
        python("./mach", "build", f"-j{make_jobs}")

    def install(self, spec: Spec, prefix: Prefix) -> None:
        python("./mach", "install")

    def test_version(self):
        """Check firefox --version output."""
        firefox = which(self.prefix.bin.firefox, required=True)
        out = firefox("--version", output=str.split, error=str.split)
        assert str(self.spec.version) in out
