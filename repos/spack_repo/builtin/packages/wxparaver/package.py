# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.packages.boost.package import Boost

from spack.package import *


class Wxparaver(AutotoolsPackage):
    """ "A very powerful performance visualization and analysis tool
    based on traces that can be used to analyse any information that
    is expressed on its input trace format.  Traces for parallel MPI,
    OpenMP and other programs can be genereated with Extrae."""

    homepage = "https://tools.bsc.es/paraver"
    url = "https://ftp.tools.bsc.es/wxparaver/wxparaver-4.9.2-src.tar.bz2"

    license("LGPL-2.1-or-later")

    version("4.13.2", sha256="a2043be1b9a0080a11630e81eff838e375e44e6aac3358af9c5c5ce44c21af07")
    version("4.13.1", sha256="8f387d023678e1bf7c7ff8342b87875e98ac8023533db4c1a73d628548301445")
    version("4.13.0", sha256="d750737b6afe91ce0631c09bb9e838cf3177510ca5fff408611548d7478a92ed")
    version("4.12.0", sha256="26b5a4f833a222643d6d340e61ba5a46c5b01c42108f24df0873215cdfb506dd")
    version("4.11.4", sha256="8f65fbeacaef003b544ecc0244a4ed9a99e9521cdd027889106fbce0b052fd8d")
    version("4.11.3", sha256="a517a25bca63a9cc9ea01404aac14f1f14c5e12132c8c2137cffe0387f1dc4ce")
    version("4.11.2", sha256="86103a6c4a6579a88dfd6141d5a8a17d924225d45e428a2165c044f4c7555670")
    version("4.11.1", sha256="b1c1cc8ce69adb095b9f8a4500250c0baa50668be60825f75d75fddca9a88f77")
    version("4.11.0", sha256="2c9e3ec717412aa0bd32949aa9ab93bacbac140fc2020b20209a27cf35ed768e")
    version("4.10.6", sha256="3c6dfb78de6a3a59435e27481da5148a1c1cdb608016c33147cc17938ea77ece")
    version("4.10.5", sha256="994b37a7064bbf74837503eb7be08be6b43ba74fdaed0c274b0ee58e33762929")
    version("4.10.4", sha256="b5609c6918154e6f67a3484debddd9f4a0ce7f83be5ab6e889d9d7e5d4333012")
    version("4.10.3", sha256="71115d09e4014523e98e59eb2fc3766a4d7e89c15bbe28ff5c57a422e963a951")
    version("4.10.2", sha256="2207aff34f3d52b46ab5a6518e76749edb5977fae43aa18d08aa7b2e5818f2e6")
    version("4.10.1", sha256="cd68e4b92eccaa477762539ac66ca00f4c43c6a4657f4134b1499b7d23413014")
    version("4.10.0", sha256="85a15502f24831178730533c587320a7452b877cd58e54e5c127fb6ba6ac8f77")
    version("4.9.2", sha256="83289584040bcedf8cab1b2ae3545191c8bdef0e11ab62b06e54cbf111f2127a")
    version("4.9.1", sha256="e89fdf563d1fc73ed0018cf0e25b458b6617ec33325ed3fdbf06397c556f3a8e")
    version("4.9.0", sha256="1f9964d7987032d01a354327845bf53ae369be5d8acf7d4e85bec81699a6ddf6")
    version("4.8.2", sha256="0d22ec362e4798d7ed21b15b607859e9bda9579e3d5b23af3812c1e32ccc192d")
    version("4.8.1", sha256="d03b04254bd3015d61374b95aeda6888f593be67286c5268849623baa2ae6e2e")
    version("4.8.0", sha256="780af8fff7cb40d1325260fb9f79210f6676f07357bc9b95b1b838862f2d1e5b")
    version("4.7.2", sha256="90107797d6af6fc3ebd9505445bb518d673edecbe5d08d1b7af01695d53241ae")
    version("4.7.1", sha256="8cbec0c5e0f8a849820f6682cbb0920ea234bb7f20d1483e38ea5d0b0ee045cd")
    version("4.7.0", sha256="81e02bcc1853455b13435172a4336ba85ba05020887d322c9678c97def03d76f")
    deprecated("@4.7.0:4.11.4", reason="retired", msg="use @4.13.2, which is maintained")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on(Boost.with_default_variants)
    depends_on("boost@:1.85")
    depends_on("wxwidgets@3.1.0:")  # NOTE: using external for this one is usually simpler
    depends_on("libxml2")
    depends_on("zlib")

    def configure_args(self):
        spec = self.spec
        args = []

        args.append("--with-boost=%s" % spec["boost"].prefix)
        args.append("--with-xml-prefix=%s" % spec["libxml2"].prefix)
        args.append("--with-wx-config=%s/wx-config" % spec["wxwidgets"].prefix.bin)
        args.append("--enable-extended-objects")
        args.append("--enable-openmp")
        args.append("--with-debug-level=release")
        
        return args

    def setup_build_environment(self, env):
        env.append_flags("CXXFLAGS", "-std=c++17")
        env.append_flags("LDFLAGS", self.spec["zlib"].libs.ld_flags)
    
    # use make install directly as expected by Paraver (See README)
    def build(self, spec, prefix):
        pass
