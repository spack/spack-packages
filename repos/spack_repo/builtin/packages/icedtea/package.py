# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Icedtea(AutotoolsPackage):
    """The IcedTea project provides a harness to build the source code from
    https://openjdk.java.net/ using Free Software build tools and adds a number
    of key features to the upstream OpenJDK codebase. IcedTea requires an
    existing IcedTea or OpenJDK install to build."""

    homepage = "https://openjdk.java.net/projects/icedtea/"
    url = "https://icedtea.wildebeest.org/download/source/icedtea-3.4.0.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "3.41.0",
        sha256="5d26f1d1543aeeee849cff5cb40b9493820a2f76e755957fe2eb2cf0971e2a2a",
        url="https://icedtea.classpath.org/download/source/icedtea-3.41.0.tar.gz",
    )
    version("3.9.0", sha256="84a63bc59f4e101ce8fa183060a59c7e8cbe270945310e90c92b8609a9b8bc88")
    version("3.8.0", sha256="ef1a9110294d0a905833f1db30da0c8a88bd2bde8d92ddb711d72ec763cd25b0")
    version("3.7.0", sha256="936302694e193791885e81cf72097eeadee5b68ba220889228b0aafbfb2cb654")
    version("3.6.0", sha256="74a43c4e027c72bb1c324f8f73af21565404326c9998f534f234ec2a36ca1cdb")
    version("3.5.1", sha256="b229f2aa5d743ff850fa695e61f65139bb6eca1a9d10af5306ad3766fcea2eb2")
    version("3.5.0", sha256="2c92e18fa70edaf73517fcf91bc2a7cc2ec2aa8ffdf22bb974fa6f9bc3065f30")
    version("3.4.0", sha256="2b606bbbf4ca5bcf2c8e811ea9060da30744860f3d63e1b3149fb5550a90b92b")

    variant("X", default=False, description="Build with GUI support.")
    variant(
        "shenandoah",
        default=False,
        description="Build with the shenandoah gc. Only for version 3+",
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("pkgconfig", type="build")
    depends_on("gmake", type="build")
    depends_on("cups")
    depends_on("java", type="build")
    with when("@3.41:"):
        depends_on("java@8", type="build")
        depends_on("bash", type="build")
        depends_on("coreutils", type="build")
        depends_on("cpio", type="build")
        depends_on("diffutils", type="build")
        depends_on("file", type="build")
        depends_on("findutils", type="build")
        depends_on("gawk", type="build")
        depends_on("grep", type="build")
        depends_on("gzip", type="build")
        depends_on("patch", type="build")
        depends_on("perl", type="build")
        depends_on("sed", type="build")
        depends_on("tar", type="build")
        depends_on("unzip", type="build")
        depends_on("which", type="build")
        depends_on("zip", type="build")

    # X11 deps required for building even when headless
    depends_on("libx11", when="~X", type="build")
    depends_on("xproto", when="~X", type="build")
    depends_on("libxext", when="~X", type="build")
    depends_on("libxtst", when="~X", type="build")
    depends_on("libxi", when="~X", type="build")
    depends_on("libxt", when="~X", type="build")
    depends_on("libxinerama", when="~X", type="build")
    depends_on("libxrender", when="~X", type="build")
    depends_on("libxcomposite", when="~X", type="build")
    depends_on("libxau", when="~X", type="build")
    depends_on("libxdmcp", when="~X", type="build")
    depends_on("gtkplus", when="~X", type="build")

    depends_on("libx11", when="+X")
    depends_on("xproto", when="+X")
    depends_on("libxext", when="+X")
    depends_on("libxtst", when="+X")
    depends_on("libxi", when="+X")
    depends_on("libxt", when="+X")
    depends_on("libxinerama", when="+X")
    depends_on("libxrender", when="+X")
    depends_on("libxcomposite", when="+X")
    depends_on("libxau", when="+X")
    depends_on("libxdmcp", when="+X")
    depends_on("gtkplus", when="+X")

    depends_on("freetype@2:")
    depends_on("fontconfig", when="@3.41: platform=linux")
    depends_on("iconv", when="@=3.41.0 platform=linux")
    depends_on("wget", type="build", when="@:3.40")
    depends_on("giflib")
    depends_on("libpng")
    depends_on("jpeg")
    depends_on("lcms")
    depends_on("zlib-api")
    depends_on("alsa-lib", when="platform=linux")

    patch("jdk-gnu-iconv.patch", when="@=3.41.0 platform=linux ^[virtuals=iconv] libiconv")

    provides("java@8", when="@3.4.0:3")

    @property
    def force_autoreconf(self):
        return self.spec.satisfies("@:3.40")

    resource(
        name="openjdk-forest",
        placement="openjdk_forest",
        sha256="5d098bc40698dec6a19231c23dcbaa614ced036021f55937e907e9e7e36b0fda",
        url="https://icedtea.classpath.org/download/drops/icedtea8/3.41.0/openjdk-git.tar.xz",
        expand=False,
        when="@=3.41.0",
    )
    resource(
        name="shenandoah",
        placement="shenandoah_src",
        sha256="a78e752b7b11cfd428349bef6c4acce92947136b5c3ecf5a02f478068019ae8a",
        url="https://icedtea.classpath.org/download/drops/icedtea8/3.41.0/shenandoah-git.tar.xz",
        expand=False,
        when="@=3.41.0 +shenandoah",
    )
    resource(
        name="aarch32",
        placement="aarch32_src",
        sha256="1a32e0b0fab41a81497534e07b13516bb906098339a3b872732f7443956f987b",
        url="https://icedtea.classpath.org/download/drops/icedtea8/3.41.0/aarch32-git.tar.xz",
        expand=False,
        when="@=3.41.0 target=arm: ~shenandoah",
    )

    resource(
        name="corba",
        placement="corba_src",
        sha256="47210b6c69dcc6193b9bf0a3d61b75b48f4fa56e8ca348e40200cfa14eca3fd1",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/corba.tar.xz",
        when="@3.4.0",
    )
    resource(
        name="hotspot",
        placement="hotspot_src",
        sha256="973d668f312b869184665def8abe4037dcd78562bf0dda40367102aca647fd76",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/hotspot.tar.xz",
        when="@3.4.0",
    )
    resource(
        name="jaxp",
        placement="jaxp_src",
        sha256="c74a8a27f1d2dfeaabfce3b5b46623e367fb0fbd5938a3aca8fcd23eb2ce1d53",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/jaxp.tar.xz",
        when="@3.4.0",
    )
    resource(
        name="jaxws",
        placement="jaxws_src",
        sha256="90642e9131f4c8922576305224278fcae72d8363956b76d4cdbf813027836cac",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/jaxws.tar.xz",
        when="@3.4.0",
    )
    resource(
        name="jdk",
        placement="jdk_src",
        sha256="ec71e37b98b4baa6831c5cb30bcc1ab18cd95993744dbc4d37a28b2dc5049896",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/jdk.tar.xz",
        when="@3.4.0",
    )
    resource(
        name="langtools",
        placement="langtools_src",
        sha256="489799c6a86fbfb7da2f2c0ec48e44970a152ea38b97bb40cc04bc09155ab39f",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/langtools.tar.xz",
        when="@3.4.0",
    )
    resource(
        name="openjdk",
        placement="openjdk_src",
        sha256="f1eb8c8e45965adcaa1e9cc70df043a825d52409e96712d266167994ff88456d",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/openjdk.tar.xz",
        when="@3.4.0",
    )
    resource(
        name="nashorn",
        placement="nashorn_src",
        sha256="3f3861e7268a3986fa8d5c940b85a0de1003f7ebb212df157a9b421ac621d6ae",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/nashorn.tar.xz",
        when="@3.4.0",
    )
    resource(
        name="shenandoah",
        placement="shenandoah_src",
        sha256="61f7cc5896791ae564aa365cb3de80b16426b42f07e5734ebd30c4483fa2fd3a",
        url="https://icedtea.wildebeest.org/download/drops/icedtea8/3.4.0/shenandoah.tar.xz",
        when="@3.4.0",
    )

    # FIXME: Packages cannot extend multiple packages, see #987
    extendable = True

    def configure_args(self):
        os.environ["POTENTIAL_CXX"] = os.environ["CXX"]
        os.environ["POTENTIAL_CC"] = os.environ["CC"]
        os.environ["WGET"] = self.spec["wget"].command.path
        args = []
        if self.spec.satisfies("~X"):
            args.append("--enable-headless")
        if self.spec.satisfies("+shenandoah"):
            args.append("--with-hotspot-build=shenandoah")
            args.append("--with-hotspot-src-zip=" + self.stage[9].archive_file)
            args.append("--with-hotspot-checksum=no")
        else:
            args.append("--with-hotspot-src-zip=" + self.stage[2].archive_file)
            args.append("--with-hotspot-checksum=no")
        args += [
            "--with-corba-src-zip=" + self.stage[1].archive_file,
            "--with-cobra-checksum=no",
            "--with-jaxp-src-zip=" + self.stage[3].archive_file,
            "--with-jaxp-checksum=no",
            "--with-jaxws-src-zip=" + self.stage[4].archive_file,
            "--with-jaxws-checksum=no",
            "--with-jdk-src-zip=" + self.stage[5].archive_file,
            "--with-jdk-checksum=no",
            "--with-langtools-src-zip=" + self.stage[6].archive_file,
            "--with-langtools-checksum=no",
            "--with-openjdk-src-zip=" + self.stage[7].archive_file,
            "--with-openjdk-checksum=no",
            "--with-nashorn-src-zip=" + self.stage[8].archive_file,
            "--with-nashorn-checksum=no",
            "--disable-maintainer-mode",
            "--disable-downloading",
            "--disable-system-pcsc",
            "--disable-system-sctp",
            "--disable-system-kerberos",
            "--with-jdk-home=" + self.spec["jdk"].home,
        ]
        return args

    @when("@3.41:")
    def configure_args(self):
        os.environ["POTENTIAL_CXX"] = os.environ["CXX"]
        os.environ["POTENTIAL_CC"] = os.environ["CC"]
        archives = {stage.resource.name: stage.archive_file for stage in self.stage[1:]}
        args = [
            "--disable-bootstrap",
            "--disable-downloading",
            "--disable-maintainer-mode",
            "--disable-system-kerberos",
            "--disable-system-pcsc",
            "--disable-system-sctp",
            "--with-jdk-home=" + self.spec["java"].home,
            "--with-openjdk-src-zip=" + archives["openjdk-forest"],
        ]
        if self.spec.satisfies("~X"):
            args.append("--enable-headless")
        for backend in ("shenandoah", "aarch32"):
            if backend in archives:
                args.extend(
                    [
                        "--with-hotspot-build=" + backend,
                        "--with-hotspot-src-zip=" + archives[backend],
                    ]
                )
        return args

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("@3.41: ~X"):
            # Configure still checks the X11 headers for a headless build.
            # Build-only dependencies do not add include paths to the compiler wrapper.
            x11_prefixes = set()
            for name in (
                "xproto",
                "libx11",
                "libxext",
                "libxtst",
                "libxi",
                "libxt",
                "libxinerama",
                "libxrender",
                "libxcomposite",
                "libxau",
                "libxdmcp",
            ):
                dependency = self.spec[name]
                prefix = dependency.prefix
                env.append_flags("CPPFLAGS", f"-I{prefix.include}")
                for directory in (prefix.lib, prefix.lib64):
                    if os.path.isdir(directory):
                        env.append_flags("LDFLAGS", f"-L{directory}")
                x11_prefixes.update(dep.prefix for dep in dependency.traverse(deptype="link"))

            # Xt's pkg-config probe also resolves X11's transitive metadata,
            # which Spack does not expose through build-only dependency edges.
            for prefix in sorted(x11_prefixes):
                # Headless OpenJDK leaves X_CFLAGS empty for its size generator.
                if os.path.isdir(prefix.include):
                    env.append_path("SPACK_STORE_INCLUDE_DIRS", prefix.include)
                for directory in ("lib", "lib64", "share"):
                    pcdir = join_path(prefix, directory, "pkgconfig")
                    if os.path.isdir(pcdir):
                        env.prepend_path("PKG_CONFIG_PATH", pcdir)

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        """Set JAVA_HOME."""

        env.set("JAVA_HOME", self.home)

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        """Set JAVA_HOME and CLASSPATH.

        CLASSPATH contains the installation prefix for the extension and any
        other Java extensions it depends on."""

        env.set("JAVA_HOME", self.home)

        class_paths = []
        for d in dependent_spec.traverse(deptype=("build", "run", "test")):
            if d.package.extends(self.spec):
                class_paths.extend(find(d.prefix, "*.jar"))

        classpath = os.pathsep.join(class_paths)
        env.set("CLASSPATH", classpath)

    def setup_dependent_run_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        """Set CLASSPATH.

        CLASSPATH contains the installation prefix for the extension and any
        other Java extensions it depends on."""
        # For runtime environment set only the path for
        # dependent_spec and prepend it to CLASSPATH
        if dependent_spec.package.extends(self.spec):
            class_paths = find(dependent_spec.prefix, "*.jar")
            classpath = os.pathsep.join(class_paths)
            env.prepend_path("CLASSPATH", classpath)
