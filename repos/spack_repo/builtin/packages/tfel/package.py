# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


# Maintainer comments:
# 18/12/2018: fix python detection
class Tfel(CMakePackage, CudaPackage, ROCmPackage):
    """
    The TFEL project is a collaborative development of CEA
    (French Alternative Energies and Atomic Energy Commission) and
    EDF (Electricite de France).

    It mostly contains the MFront code generator which translates
    a set of closely related domain specific languages into plain C++
    on top of the TFEL libraries. MFront handles material properties,
    mechanical behaviours and simple point-wise models. Interfaces
    are provided for several finite element solvers, such as:
    Abaqus/Standard, Abaqus/Explicit, Ansys APDL, Cast3M,
    Europlexus, Code_Aster, CalculiX and a few others.

    MFront comes with an handy easy-to-use tool called MTest that can
    test the local behaviour of a material, by imposing independent
    constraints on each component of the strain or the stress.
    """

    homepage = "https://thelfer.github.io/tfel/web/index.html"
    url = "https://github.com/thelfer/tfel/archive/TFEL-4.0.tar.gz"
    git = "https://github.com/thelfer/tfel.git"
    maintainers("thelfer", "trsxvz")

    license("CECILL-2.1")

    # development branches
    version("master", branch="master")
    version("rliv-5.2", branch="rliv-5.2")
    version("rliv-5.1", branch="rliv-5.1")
    version("rliv-5.0", branch="rliv-5.0")
    version("rliv-4.2", branch="rliv-4.2")
    version("rliv-4.1", branch="rliv-4.1")
    version("rliv-4.0", branch="rliv-4.0")
    version("rliv-3.4", branch="rliv-3.4")
    version("rliv-3.3", branch="rliv-3.3")
    version("rliv-3.2", branch="rliv-3.2")
    version("rliv-3.1", branch="rliv-3.1")
    version("rliv-3.0", branch="rliv-3.0")
    version("rliv-2.0", branch="rliv-2.0")
    version("rliv-1.2", branch="rliv-1.2")

    # Development versions used by the mfem-mgis package:
    version(
        "snapshot-for-mfemmgis-1.0.4",
        tag="TFEL-5.2dev-MFEMMGIS-1.0.4",
        commit="ae4ba465461b61da7ecffea06c5de7004ac267a3",
    )
    version("snapshot-for-mfemmgis-1.0.1", commit="4f8a0ff5878491e7dd16e453d9f960a6df35c03f")
    version("snapshot-for-mfemmgis-1.0.0", commit="f2d62e8eae00235a2b794ff1a6c3b28b10c7b5b9")

    # released versions
    version("5.2.0", sha256="73295289a7218df22fcbb59d75791862060e1723f3dcc8c5662395dd6b40fea0")
    version("5.1.1", sha256="0e4531f46f2e438a729bbfe95fd466c1cabaf104cb3fe325d78f29f6bc2d1ecd")
    version("5.0.3", sha256="23981cb2a0ca94736550bdd9f1d71f7792cb17f763e40c34767e5be82e71a39b")
    version("4.2.6", sha256="a49f3f2116cbb69c9765a14ebacabf9ce04b51c5d9c7aa4370ea5a6160c95267")
    version("4.1.7", sha256="725c4f6c442fc8823175c187b48e42f0b0b58a20d1e30562a769e8e35683673a")
    version("4.0.8", sha256="838ee81f1ef117088793d1e041ea2a755e2a9a346ddaa20e8d111a1f0795ed02")

    with default_args(deprecated=True):
        version("5.1.0", sha256="1afd98200de332e97e86d109ce0e1aaa8f18cc6c6c81daec3218809509cdfad7")
        version("5.0.2", sha256="910612fd9b76d0708a05d2b68a0d83f9f89aecd2127b097e2923083acc504c45")
        version("5.0.1", sha256="820b2f9d54e237b2c2d9d6f06aaf7d4a1d3f34fb373e6549bee4fd8b55ecfad1")
        version("5.0.0", sha256="fe1ec39eba7f23571c2b0c773dab1cc274fee4512c5b2f2fc54b231da4502e87")
        version("4.2.5", sha256="126d3592994f9ba107ea6300d2adbe474f8208ade85ceda5264b223ebcf2f901")
        version("4.2.4", sha256="6dfdaba314a9f6b3517895d056fa3a9b6aa107dda6f69dae21ca3a93982e15fb")
        version("4.2.3", sha256="a4f636ff9aeb6146a2d4f4bfd261092d6aa6c89be1ca725cefa8c02a5ec5183a")
        version("4.2.2", sha256="021864ad5b27ffce1915bcacc8f39f3e8a72ce6bd32e80a61ea0998a060180e5")
        version("4.2.1", sha256="14f27257014a992a4e511f35390e4b9a086f6a5ed74087f891f8c00306f1758f")
        version("4.2.0", sha256="cf8a309c4d19a8e36232f8540ff28aa0d6285645f8dfb1ac57dd481ba3453e02")
        version("4.1.6", sha256="0ee5176fa3abb5307d2e1cfdfa1f3a57c4d6c95426e090acc13378c4ba27c7ce")
        version("4.1.5", sha256="545fa3b91f3fe34835ea42efc7f12a384835c0964b3fa1bc739a143cfb9da206")
        version("4.1.4", sha256="a7db8e997a8d8cdf0551afc0b4370c698f97def3d9afc6939fed55ff9aadcaed")
        version("4.1.3", sha256="c1d47345194fcffe98ff15b454ba721432e58b1943427362af8653ee8663875a")
        version("4.1.2", sha256="e9e7c2aeef7d19f92ffd83b2a7fc54186e648d25e42696b5cba7c4bfa194276a")
        version("4.1.1", sha256="e0f229094e88a2d6c6a78ae60fa77d2f4b8294e9d810c21fd7df61004bf29a33")
        version("4.1.0", sha256="7505c41da9df5fb3c281651ff29b58a18fd4d91b92f839322f0267269c5f1375")
        version("4.0.7", sha256="44c1dbdb98e5540b16b8216d7c893b9b7f3df8dfdd7a7a0cee979d87c5843f52")
        version("4.0.6", sha256="f7d843cdffd299220095782afc6aac698c7599ca582fc20a6605b2bbfce0db90")
        version("4.0.5", sha256="e0c0f937d6b826d90897ec28d1a6f03ae8dd2e2383f0ed986771e3cc49fa8921")
        version("4.0.4", sha256="cc2926387c1e948866f9e0e8f0f09b699d072cc6fd1d345631cb0038d8292817")
        version("4.0.3", sha256="c21c13fbd5ad8f52e9874a7931c619b9b7e69d69a2ab003e09628a1e9945542d")
        version("4.0.2", sha256="f5c8a285e00f334fd3e1a95f9a393fed393990ee827dae3766da1decfaa1074e")
        version("4.0.1", sha256="f54741b7e654cb12511ca68c6494a4789ba41b5ada4cd345ad2bc7da631309d1")
        version("4.0.0", sha256="7a0c32c8a9cd2fd65cbcb54fff802f303665d7cba5d46f92ff3d55f057c92845")
        version(
            "3.4.11", sha256="a5a3963f1a6c53bbe85223fc543c296f1bb04bf85a530e99da129c93965b3c70"
        )
        version(
            "3.4.10", sha256="31774eceb34ec8ea488024913f14d20e8747e26dd019619398e96167890c351d"
        )
        version("3.4.9", sha256="cb9b337eb872f631d6bf37b20f62512f93819b39325b1ebb6840cc723a5fbbc3")
        version("3.4.8", sha256="cd6b1493accb251378e082b305a51601b7df48a428d03f1970fbb78a900f37fd")
        version("3.4.7", sha256="5b79b58b9f234169eb47358f9717e8ae7401533e4e645f442194fcefdb4bcb98")
        version("3.4.6", sha256="88c3d076ca360ffbadb6ffeb6cbc1267a9da0e098e7c182407501820ba2bf6e7")
        version("3.4.5", sha256="064d6926106e0052829182087a025f58fc3e98dfb69967e0795d9cdb4e1500b9")
        version("3.4.4", sha256="a518a7a761fec6c92fab6dc9df5694c28aad2554c7c649d707dfdc71fe93d2ca")
        version("3.4.3", sha256="e58515effe57d473385fe0b592d9e1d1286c0901496c61268d9efd92a2550849")
        version("3.4.2", sha256="f39e65b2282fd3b108081388f161ba662407b192fed68fafe324c7528026a202")
        version("3.4.1", sha256="04cd4257e39e1b05e02b12ad941106fff4d439934bdfe6e950c08bab23e2a4ba")
        version("3.4.0", sha256="176feb4c1726d0f21f4c656b20620dce6f99ab7f5f09a66905aeb643a316bbc1")
        version(
            "3.3.10", sha256="ef2bd6096c720c500499ccc12104818d29df90ccec5b37f915c93a967b4cba38"
        )
        version("3.3.9", sha256="8dc49c62bb09071170f326a860f0250ae015aef49184a093b9bcb4836c1c4664")
        version("3.3.8", sha256="8a23d8c00e26fa7d7086dd5b8d83273fc9cc0a41f1be0a484ac1a4d56c1d7aad")
        version("3.3.7", sha256="6bb99af2a218fd712693367d3dfe62f04f78ac5cc13b7f46d9176321230cf06d")
        version("3.3.6", sha256="e56e999675fe08b0efdcbdd8b4bde8ab45d249098ec8d9641104819eb930bedf")
        version("3.3.5", sha256="4319a7a6363f69f7f0c78abb0741bc90b49dc777831c2886b13aca61c79bae04")
        version("3.3.4", sha256="3829e0b07520a14b17a8e75f879683a0d97b04b897aeb3ad0dd96dc94c0fcd6b")
        version("3.3.3", sha256="5a1fb43a8086e594e0a7234c1f227e6e005d384fd84affe3acadccb68fe2bbf6")
        version("3.3.2", sha256="17127ffdf92367c10041258f70a88ac3dcb0a7d89c1766a6aa1ebaeb4d03d55d")
        version("3.3.1", sha256="ad07329c25874832fbacc999b5f88d9b9ab84415bc897a6f3cae5b4afcd7661f")
        version("3.3.0", sha256="884ad68b0fbbededc3a602d559433c24114ae4534dc9f0a759d31ca3589dace0")
        version(
            "3.2.15", sha256="5cb389f83c6cdc4f82c328c44d353914ed1dc945aad381984489437c21bf37c4"
        )
        version(
            "3.2.14", sha256="f44d063fb6ad7b86f67b55b3752c8508082e76131614149ef304d6aaa56c7d26"
        )
        version(
            "3.2.13", sha256="412071c243e9bcd1eeb7fb8edc209cd0fb689969af319b7553ecc7f60fa9de2e"
        )
        version(
            "3.2.12", sha256="7c0fecbf2ee603c8415ae64282b9cd2a6739d19c73fc79ab72beca29f7072dca"
        )
        version(
            "3.2.11", sha256="3f00343e5cd66d3a95903cbd08f078d48cea75b64b444e3b48dddf3aa5a6aa02"
        )
        version(
            "3.2.10", sha256="3fe24a2811811d68ce5735f601d12fae7b1da465ac5b2917bd0887782218f2bd"
        )
        version("3.2.9", sha256="4ee26f2b5db24dc10113100ae0165cbbe8c7960c99c0e64ec96410788774aa54")
        version("3.2.8", sha256="8bc3db975a87c3f0da3a857ab45cd237ee02f4ab35094a7db28b01d92676a78c")
        version("3.2.7", sha256="05a055a955dd52f0b2dbf9d518a86c58805b2b63f3766268d72cacd6126c187d")
        version("3.2.6", sha256="ae80c76d92aeae207e307436aed32bbaed913a437ae57b5ee128ce4f543f20a9")
        version("3.2.5", sha256="194e799ca8d2f7ffea25aa3842c48cfc12850c252d851ce03941b5e3ae533b21")
        version("3.2.4", sha256="e7ac7e61fb3e02301285885bb3dc81ca1b09bd6e2929d15c755555d66088fe33")
        version("3.2.3", sha256="ac429c50ad1901d9d6e518a1cf6505d7a404c21d8ad3c6e5b0acecc77f20e3f7")
        version("3.2.2", sha256="69b01ae0d1f9140b619aaa9135948284ff40d4654672c335e55ab4934c02eb43")
        version("3.2.1", sha256="12786480524a7fe86889120fb334fa00211dfd44ad5ec71e2279e7adf1ddc807")
        version("3.2.0", sha256="089d79745e9f267a2bd03dcd8841d484e668bd27f5cc2ff7453634cb39016848")
        version(
            "3.1.18", sha256="4709c31a283bcf9a09db33a1dd971b02ae120b62a2010c2b7eb2b1076d37eca4"
        )
        version(
            "3.1.17", sha256="0d7d7f1de1243d5a3e93b8ca4ff5f78c272a26e02e893da483c3de1ec35ae589"
        )
        version(
            "3.1.16", sha256="ec6d8d5280426dfcad9de174a2156b76ab9c99f52b4d1436b63ed4d042550efe"
        )
        version(
            "3.1.15", sha256="5fcf7b56cbc01892c43361055575fcb3a464e4115c71252f6025363082cb6df6"
        )
        version(
            "3.1.14", sha256="04a11c146dede67777b3311e838305c9f5856d56154b263dc8b23168226b51f1"
        )
        version(
            "3.1.13", sha256="f0e5dddb5d32931dcab2d060029da31aacb47cd3251297d701b86d93c8fa0255"
        )
        version(
            "3.1.12", sha256="770aa4680063ddd7be4f735ed1ec9402e83502d1ceb688c79cdba27490b7bf98"
        )
        version(
            "3.1.11", sha256="578e3463db029bfed7b24bfa1226394e6998cc95959b46246ab9bf5cfb6d65f0"
        )
        version(
            "3.1.10", sha256="635a2507f139bb6d893e0a7bb223cd1d9ddab5dfddee179a3b2e9f8b0b63e065"
        )
        version("3.1.9", sha256="8aeb020beddd125c207271e01d3e7d3985a91268dbf0bbc6132d217cc72b12a8")
        version("3.1.8", sha256="8c99ef80a27b3e791d78de2ceb1111396989942424697eccbc886edc3983163f")
        version("3.1.7", sha256="9cd8beab96c8f9cc5647a3452e61b06968a172f5875a72db227e6148fdbf294c")
        version("3.1.6", sha256="27684884cff441a6c548ffe5d88e35e2b532ed100c97e3125e89c82985a08c50")
        version("3.1.5", sha256="e22cf2110f19666f004b8acda32e87beae74721f82e7f83fd0c4fafb86812763")
        version("3.1.4", sha256="8dc2904fc930636976baaf7e91ac89c0377afb1629c336343dfad8ab651cf87d")
        version("3.1.3", sha256="2022fa183d2c2902ada982ec6550ebe15befafcb748fd988fc9accdde7976a42")
        version("3.1.2", sha256="2eaa191f0699031786d8845ac769320a42c7e035991d82b3738289886006bfba")
        version("3.1.1", sha256="a4c0c21c6c22752cc90c82295a6bafe637b3395736c66fcdfcfe4aeccb5be7af")
        version("3.1.0", sha256="dd67b400b5f157aef503aa3615b9bf6b52333876a29e75966f94ee3f79ab37ad")
        version(
            "3.0.18", sha256="fedc343c22f97f8eb600fd8cf7ab6f8fc3d02ad6e707787e3b3f32dfa2f77c31"
        )
        version(
            "3.0.17", sha256="4e13068c63e2e90518484c3f9f2acf1e2860142995f32a4dade78a5d0f227878"
        )
        version(
            "3.0.16", sha256="3e03778ee3514304b008d40c0f7ec5c22a9ec56bc7d26d84d81ae3a32709e8e3"
        )
        version(
            "3.0.15", sha256="ff5b51f7665ec639ed10fa1aaf3370cf21d85bc3a81439ab482a82957e94eeca"
        )
        version(
            "3.0.14", sha256="5422031c63ffbd43436bd1471e107b6821649b8f2da5db77fce363a72c1d752c"
        )
        version(
            "3.0.13", sha256="04987d318c46294853481fa987dd09e8ca38493b8994a363d20623f9b8f009ff"
        )
        version(
            "3.0.12", sha256="f7dae9e5a00c721445b3167ec7bc71747bab047ddb36103f232b72d3e4d3cd00"
        )
        version(
            "3.0.11", sha256="3d2d249534563887d301f6be5c4c2e4be33258b9d712d550d4c71271b764cc2d"
        )
        version(
            "3.0.10", sha256="1604f22948b4af6ef84839d97909f7011ce614254e1a6de092ddc61832f7d343"
        )
        version("3.0.9", sha256="461dbb9e78fb6de9eaff21e387f5441020a077bba51d47b6510f11312e5ee333")
        version("3.0.8", sha256="3639f11d14278e20814e8673e097d26161e26117128289516be5b1b1e1387e57")
        version("3.0.7", sha256="4f4e04a1c1f360f27bbd4f72268dd31b46e2cef676ea8d36c35f21569540c76f")
        version("3.0.6", sha256="3359e928dbde0f9ddbc9cd62bd2c2dbafe38543aad68fda9f3768fcc5c219f66")
        version("3.0.5", sha256="abf58f87962cf98b6129e873a841819a2a751f2ebd4e08490eb89fb933cd7887")
        version("3.0.4", sha256="e832d421a0dc9f315c60c5ea23f958dcaa299913c50a4eb73bde0e053067a3cc")
        version("3.0.3", sha256="3ff1c14bcc27e9b615aab5748eaf3afac349050b27b55a2b57648aba28b801ac")
        version("3.0.2", sha256="edd54ac652e99621410137ea2f7f90f133067615a17840440690365e2c3906f5")
        version("3.0.1", sha256="fa239ddd353431954f2ab7443cf85d86c862433e72f7685c1b933ae12dbde435")
        version("3.0.0", sha256="b2cfaa3d7900b4f32f327565448bf9cb8e4242763f651bff8f231f378a278f9e")
        version("2.0.4", sha256="cac078435aad73d9a795516f161b320d204d2099d6a286e786359f484355a43a")

    # solvers interfaces, from the first version that has each of them
    variant("castem", default=True, description="Enables Cast3M interface")
    variant("aster", default=True, description="Enables Code_Aster interface")
    variant(
        "cyrano",
        default=True,
        when="@2.0.4:,rliv-2.0:rliv-5.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4",
        description="Enables Cyrano interface",
    )
    with when("@3.0:,rliv-3.0:rliv-5.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4"):
        variant(
            "abaqus",
            default=True,
            description="Enables Abaqus/Standard and Abaqus/Explicit interfaces",
        )
        variant("java", default=False, description="Enables java interface")
    with when(
        "@3.0:5.0,rliv-3.0:rliv-5.0,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.1"
    ):
        variant("europlexus", default=True, description="Enables Europlexus interface")
    with when("@3.1:,rliv-3.1:rliv-5.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4"):
        variant("calculix", default=True, description="Enables CalculiX interfaces")
        variant("ansys", default=True, description="Enables Ansys APDL interface")
    with when("@3.2:,rliv-3.2:rliv-5.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4"):
        variant("lsdyna", default=True, description="Enables LS-DYNA interface")
    with when("@3.3:,rliv-3.3:rliv-5.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4"):
        variant("comsol", default=True, description="Enables comsol interface")
        variant("diana-fea", default=True, description="Enables DIANA-FEA interface")

    variant("fortran", default=True, description="Enables fortran interface")
    variant("python", default=True, description="Enables python interface")
    variant("python_bindings", default=True, description="Enables python bindings")

    variant(
        "tdls",
        default=False,
        when="@5.2:,rliv-5.2",
        description="Makes TDLS linear solvers available in TFEL/MFront",
    )
    variant(
        "tdls_default",
        default=False,
        when="+tdls",
        description="Uses TDLS as the default linear solver in MFront",
    )

    # backends of the generic-parallel interface: mfront compiles the generated
    # sources with the compilers and the libraries that TFEL was built with
    for _backend in ("cuda", "rocm"):
        requires(
            "@5.2:,rliv-5.2",
            when=f"+{_backend}",
            msg="the generic-parallel interface is available from TFEL 5.2",
        )
    with when("@5.2:,rliv-5.2"):
        # CudaPackage checks this clang as if it were the host compiler of nvcc:
        # ^cuda+allow-unsupported-compilers disables this check
        variant(
            "cuda_clang",
            default=False,
            when="+cuda",
            description="Use clang (instead of nvcc) to compile CUDA code",
        )
        variant("sycl", default=False, description="Enables the SYCL backend (icpx)")
        variant("stlpar", default=False, description="Enables the parallel STL backend")
        variant("kokkos", default=False, description="Enables the Kokkos backend")
        variant("arcane", default=False, description="Enables the Arcane backend")

    with default_args(type=("build", "link", "run")):
        depends_on("cuda", when="+cuda")
        # minimum versions that compile the generated sources
        depends_on("cuda@12.4:", when="+cuda~cuda_clang")
        depends_on("llvm@17:+clang", when="+cuda_clang")
        # first version of clang that knows each architecture
        for _version, _archs in (
            ("18", ("90a",)),
            ("20", ("100", "100a", "101", "101a", "120", "120a")),
            ("22", ("103", "103a", "121", "121a")),
        ):
            for _arch in _archs:
                depends_on(f"llvm@{_version}:", when=f"+cuda_clang cuda_arch={_arch}")
        depends_on("hip@6.1:", when="+rocm")
        for _compiler in ("gcc", "llvm", "intel-oneapi-compilers"):
            depends_on("tbb", when=f"+stlpar %cxx={_compiler}")
        depends_on("intel-tbb+shared", when="+stlpar ^[virtuals=tbb] intel-tbb")
        depends_on("kokkos@5:+shared", when="+kokkos")
        depends_on("arcane-framework@4.2.5.0:", when="+arcane")
        # Kokkos and Arcane give their own CUDA compiler to the generated sources
        depends_on("kokkos+cuda+wrapper", when="+kokkos+cuda~cuda_clang")
        depends_on("kokkos+cuda~wrapper %cxx=llvm", when="+kokkos+cuda_clang")
        depends_on("arcane-framework+cuda~cuda_clang", when="+arcane+cuda~cuda_clang")
        depends_on("arcane-framework+cuda+cuda_clang", when="+arcane+cuda_clang")
        for _variant, _library in (("kokkos", "kokkos"), ("arcane", "arcane-framework")):
            for _arch in CudaPackage.cuda_arch_values:
                depends_on(
                    f"{_library}+cuda cuda_arch={_arch}",
                    when=f"+{_variant}+cuda cuda_arch={_arch}",
                )
            for _target in ROCmPackage.amdgpu_targets:
                depends_on(
                    f"{_library}+rocm amdgpu_target={_target}",
                    when=f"+{_variant}+rocm amdgpu_target={_target}",
                )
    requires("%cxx=intel-oneapi-compilers", when="+sycl", msg="+sycl requires icpx")
    # no sycl/sycl.hpp
    conflicts("%oneapi@:2022", when="+sycl", msg="+sycl requires icpx 2023 or later")
    requires(
        "%cxx=gcc",
        "%cxx=llvm",
        "%cxx=intel-oneapi-compilers",
        "%cxx=nvhpc",
        policy="one_of",
        when="+stlpar",
        msg="+stlpar requires g++, clang++, icpx or nvc++",
    )
    # the rules on cuda and hip only apply with the variants of tfel
    for _variant, _library in (("kokkos", "kokkos"), ("arcane", "arcane-framework")):
        for _gpu in ("cuda", "rocm"):
            conflicts(
                f"^{_library}+{_gpu}",
                when=f"+{_variant}~{_gpu}",
                msg=f"{_library}+{_gpu} requires tfel+{_gpu}",
            )
    for _option in ("cmake_lang", "openacc", "openmptarget"):
        conflicts(f"^kokkos+{_option}", when="+kokkos", msg=f"TFEL refuses kokkos+{_option}")
    conflicts(
        "%oneapi",
        when="+cuda~cuda_clang ^cuda~allow-unsupported-compilers",
        msg="nvcc does not support icpx as host compiler",
    )
    # clang@:21 includes headers that CUDA 13 no longer has
    conflicts("^cuda@13:", when="+cuda_clang ^llvm@:21", msg="CUDA 13 requires clang 22")
    # __float128 in the device code, from the libstdc++ of GCC 14
    conflicts("%gcc@14:", when="+cuda_clang ^llvm@:18")
    # std::bit_cast in the generated sources, which libstdc++ has from GCC 11
    # (arcane-framework refuses GCC 10 itself)
    for _backend in ("cuda", "rocm", "stlpar", "kokkos"):
        conflicts("%gcc@:10", when=f"+{_backend}")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("fortran", type="build", when="+fortran")

    # before 5.2, the minimum declared by TFEL is lower than what it needs
    with default_args(type="build"):
        # CMake package of Boost
        depends_on("cmake@3.3:", when="+python_bindings")
        # C++17
        depends_on("cmake@3.8:", when="@4.0.0:4.0.3,4.1.0:4.1.2,4.2.0:4.2.1")
        # C++20
        depends_on("cmake@3.12:", when="@snapshot-for-mfemmgis-1.0.0")
        # $<COMPILE_LANGUAGE:C,CXX>
        depends_on(
            "cmake@3.15:",
            when="@3.0.14:3.0,3.1.14:3.1,3.2.11:3.2,3.3.6:3.3,3.4.7:3.4,"
            "4.0.4:4.0,4.1.3:4.1,4.2.2:4.2,5:,rliv-3.0:rliv-5.2,"
            "snapshot-for-mfemmgis-1.0.1:snapshot-for-mfemmgis-1.0.4",
        )
        depends_on("cmake@3.20:", when="@5.2:,rliv-5.2")
        # these versions set CMake policies to OLD, which CMake 4 refuses
        depends_on(
            "cmake@:3",
            when="@2.0.4,3.0.0:3.0.14,3.1.0:3.1.14,3.2.0:3.2.11,3.3.0:3.3.6,3.4.0:3.4.7,"
            "4.0.0:4.0.4,4.1.0:4.1.3,4.2.0:4.2.2,5.0.0,rliv-1.2,rliv-2.0,"
            "snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.1",
        )

    depends_on("java", when="+java")
    # header-only, but tfel-config hard-codes its include path, which mfront
    # uses to compile the generated behaviours
    depends_on("tdls", when="+tdls", type=("build", "link", "run"))
    depends_on("python", when="+python", type=("build", "link", "run"))

    # TFEL enables its python support as soon as the bindings are enabled
    requires("+python", when="+python_bindings")
    with when("+python_bindings"):
        depends_on("py-numpy", type=("build", "link", "run"))

        with when("@5.1:,rliv-5.1:rliv-5.2,snapshot-for-mfemmgis-1.0.4"):
            depends_on("py-pybind11", type=("build", "link", "run"))

        with when(
            "@2.0.4:5.0,rliv-1.2:rliv-5.0,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.1"
        ):
            depends_on("boost+python+numpy", type=("build", "link", "run"))

        extends("python", when="+python_bindings")

    # C++17
    conflicts(
        "%gcc@:7",
        when="@4:,rliv-4.0:rliv-5.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4",
    )
    # C++20 concepts
    conflicts(
        "%gcc@:9",
        when="@5:,rliv-5.0:rliv-5.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4",
    )
    # std::bit_cast, or its fallback for older versions of libstdc++
    conflicts("%gcc@:10", when="@5.0.2:5.0,5.1.0,rliv-5.0")
    # constrained templates defined out of their class
    for _compiler in ("clang@:15", "oneapi@:2022"):
        conflicts(
            f"%{_compiler}",
            when="@5.0.0:5.0.1,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.1",
        )
    # clang 16 and the versions of icpx close to it reject the quantities
    for _compiler in ("clang@16", "oneapi@2023.1:2023.2"):
        conflicts(
            f"%{_compiler}",
            when="@5:,rliv-5.0:rliv-5.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4",
        )
    conflicts(
        "+castem",
        when="@2.0.4,rliv-1.2,rliv-2.0 ~fortran",
        msg="the Cast3M interface of this version requires +fortran",
    )
    # code that GCC 15 and clang 19 reject, fixed in later patch releases
    patch(
        "https://github.com/thelfer/tfel/commit/8a29e3182e84cfd87eb1b3ad68e33ab7e3694b68.patch?full_index=1",
        sha256="43ac653b28afdc0ccf56c105f5ab55d5cbfb164638e55afbef2aca155597f311",
        when="@4.0.0:4.0.3,4.1.0:4.1.2,4.2.0:4.2.1,"
        "snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.1",
    )
    # std::ostringstream used without <sstream>, fixed on master
    patch(
        "https://github.com/thelfer/tfel/commit/b54d1fdfbccc62c8b73fa5b2dd202a8ca240efcf.patch?full_index=1",
        sha256="d719fc71042493e6c191f20f69ca843d32bfa2106853bde10d3d1956bd48fcba",
        when="@snapshot-for-mfemmgis-1.0.4",
    )

    def flag_handler(self, name, flags):
        if name == "cxxflags":
            # TFEL only adds it to its own flags, disabled below
            if self.spec.satisfies("@3.0.6:3.0,rliv-3.0"):
                flags.append("-DNO_RUNTIME_CHECK_BOUNDS")
            # headers used without being included, fixed in later patch releases
            if self.spec.satisfies(
                "@3.0.0:3.0.5,3.1.0:3.1.11,3.2.0:3.2.8,3.3.0:3.3.4,3.4.0:3.4.4,"
                "4.0.0:4.0.2,4.1.0:4.1.1,4.2.0"
            ):
                flags.extend(["-include ostream", "-include cstdint", "-include algorithm"])
        return (flags, None, None)

    def cmake_args(self):
        args = []

        args.append("-DUSE_EXTERNAL_COMPILER_FLAGS=ON")
        # some versions up to 3.3.0 ignore the previous option and use -march=native
        args.append(self.define("enable-portable-build", True))
        args.append("-Denable-website=OFF")
        args.append("-Denable-doxygen-doc=OFF")
        args.append("-Denable-reference-doc=OFF")
        # these versions use dynamic exception specifications, removed in C++17
        if self.spec.satisfies("@2.0.4,rliv-2.0"):
            args.append(self.define("enable-cxx-11", True))

        for i in [
            "fortran",
            "java",
            "aster",
            "abaqus",
            "calculix",
            "ansys",
            "europlexus",
            "cyrano",
            "lsdyna",
            "python",
            "comsol",
            "diana-fea",
        ]:
            args.append(self.define_from_variant(f"enable-{i}", f"{i}"))

        args.append(self.define_from_variant("local-castem-header", "castem"))
        args.append(self.define_from_variant("enable-python-bindings", "python_bindings"))
        # numpy is only used by the python bindings, but since 3.4.8 it is required
        # as soon as python is enabled, unless numpy support is disabled
        args.append(self.define_from_variant("enable-numpy-support", "python_bindings"))
        # 5.2 uses any pybind11-stubgen that it finds otherwise
        args.append(self.define("enable-pybind11-stubgen", False))
        args.append(self.define_from_variant("enable-tdls", "tdls"))
        args.append(
            self.define_from_variant(
                "enable-tdls-as-default-linear-system-solver-in-mfront", "tdls_default"
            )
        )

        if self.spec.satisfies("@5.2:,rliv-5.2"):
            args.extend(self.generic_parallel_args())

        if self.spec.satisfies("+python"):
            # Note: calls find_package(PythonLibs) before find_package(PythonInterp), so these
            # variables are required.
            python = self.spec["python"]
            args.append("-DPYTHON_LIBRARY={0}".format(python.libs[0]))
            args.append("-DPYTHON_INCLUDE_DIR={0}".format(python.headers.directories[0]))
            args.append("-DPython_ADDITIONAL_VERSIONS={0}".format(python.version.up_to(2)))

        if "+python_bindings" in self.spec:
            if "boost" in self.spec:
                python = self.spec["python"].command
                numpy_include = python(
                    "-c", "import numpy; print(numpy.get_include())", output=str
                ).strip()
                args.append(self.define("NUMPY_INCLUDE_DIRS", numpy_include))
                args.append("-DBOOST_ROOT={0}".format(self.spec["boost"].prefix))
                args.append("-DBoost_NO_SYSTEM_PATHS=ON")

        return args

    def generic_parallel_args(self):
        spec = self.spec
        # the compiler wrapper of Spack only works during the build
        args = [self.define("TFEL_CXX_COMPILER", self["cxx"].cxx)]
        configurations = []
        if spec.satisfies("+cuda"):
            if spec.satisfies("+cuda_clang"):
                configurations.append("cuda-clang")
                clang = join_path(spec["llvm"].prefix.bin, "clang++")
                args.append(self.define("TFEL_CLANGXX_COMPILER", clang))
            else:
                configurations.append("cuda-nvcc")
            # without cuda_arch, nvcc uses its default architectures and clang
            # the GPU of the machine
            if not spec.satisfies("cuda_arch=none"):
                args.append(self.define_from_variant("CMAKE_CUDA_ARCHITECTURES", "cuda_arch"))
        if spec.satisfies("+rocm"):
            configurations.append("hip-hipcc")
            args.append(self.define("HIP_PLATFORM", "amd"))
            args.append(self.define("TFEL_HIPCC_COMPILER", spec["hip"].prefix.bin.hipcc))
            args.append(self.define_from_variant("CMAKE_HIP_ARCHITECTURES", "amdgpu_target"))
        if spec.satisfies("+sycl"):
            configurations.append("sycl-default-icpx")
        if spec.satisfies("+stlpar"):
            for compiler, configuration in (
                ("gcc", "stlpar-parunseq-gcc"),
                ("llvm", "stlpar-parunseq-clang"),
                ("intel-oneapi-compilers", "stlpar-parunseq-icpx"),
                ("nvhpc", "stlpar-parunseq-nvhpc-gpu"),
            ):
                if spec.satisfies(f"%cxx={compiler}"):
                    configurations.append(configuration)
        if spec.satisfies("+kokkos"):
            configurations.append("kokkos")
        if spec.satisfies("+arcane"):
            configurations.append("arcane")
            args.append(self.define("Arccore_ROOT", spec["arcane-framework"].prefix))
        args.append(self.define("generic-parallel-configurations", configurations))
        return args

    @property
    def cmake_prefix_paths(self):
        # the CMake packages are here, where find_package does not look
        return [self.prefix, self.prefix.share.tfel.cmake]

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # TFEL would build the Cast3M interface against this installation
        if self.spec.satisfies("~castem"):
            env.unset("CASTEMHOME")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.set("TFELHOME", self.prefix)
        env.append_path("LD_LIBRARY_PATH", self.prefix.lib)
        # mfront calls nvcc without this option
        if self.spec.satisfies("+cuda~cuda_clang ^cuda+allow-unsupported-compilers"):
            env.append_flags("NVCC_APPEND_FLAGS", "-allow-unsupported-compiler")

    def check(self):
        """Skip the target 'test' which doesn't build all test programs used by tests"""
        with working_dir(self.build_directory):
            if self.generator == "Unix Makefiles":
                self._if_make_target_execute("check")
            elif self.generator == "Ninja":
                self._if_ninja_target_execute("check")
