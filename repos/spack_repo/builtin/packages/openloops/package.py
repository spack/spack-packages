# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


def read_collection(filename):
    """Read the names of the processes in a collection file next to this package."""
    with open(os.path.join(os.path.dirname(__file__), filename), encoding="utf-8") as f:
        return f.read().split()


class Openloops(Package):
    """The OpenLoops 2 program is a fully automated implementation of the
    Open Loops algorithm combined with on-the-fly reduction methods,
    which allows for the fast and stable numerical evaluation of tree
    and one-loop matrix elements for any Standard Model process
    at NLO QCD and NLO EW."""

    homepage = "https://openloops.hepforge.org/"
    url = "https://gitlab.com/openloops/OpenLoops/-/archive/OpenLoops-2.1.3/OpenLoops-OpenLoops-2.1.3.tar.gz"

    tags = ["hep"]

    license("GPL-3.0-only")
    version("2.1.5", sha256="dbb2bdf160725dca4e80d85403ce6d1f55a15754ba863fcc62febc42efc34bc2")
    version("2.1.4", sha256="3423688d016ffcda3b738de89418338e95249276ac634e77f356a20deb57daaa")
    version("2.1.3", sha256="b26ee805d63b781244a5bab4db09f4a7a5a5c9ed371ead0d5260f00a0a94b233")
    version("2.1.2", sha256="f52575cae3d70b6b51a5d423e9cd0e076ed5961afcc015eec00987e64529a6ae")
    version("2.1.1", sha256="f1c47ece812227eab584e2c695fef74423d2f212873f762b8658f728685bcb91")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")

    # OpenLoops requires gfortran 4.6 or later, or ifort
    requires(
        "%fortran=gcc",
        "%fortran=intel",
        "%fortran=intel-oneapi-compilers",
        policy="one_of",
        msg="OpenLoops requires gfortran or ifort",
    )

    # conflicts because there is a scons 3.0.5 in 2.1.2
    conflicts("^python@3.12:", when="@:2.1.2")

    # The process code is unversioned upstream: files are replaced in place on the server that
    # `openloops libinstall` downloads from (www.physik.uzh.ch), so checksums do not stay valid.
    #
    # FIXME: this is a secondary source, namely the dated snapshot of the upstream repository
    # which the LCG project at CERN keeps for its own builds. Replace it when the OpenLoops
    # authors provide a versioned archive. Files that are unchanged keep their checksum, and
    # Spack source mirrors look them up by checksum, so mirrored copies survive a change of URL.
    # Processes updated upstream after the snapshot are out of date here, e.g. ppllj, ppllj_ew
    # and pplla do not have the mmx channels which were added later.
    process_url = (
        "https://lcgpackages.web.cern.ch/tarFiles/sources/MCGeneratorsTarFiles/"
        "openloop-processes/250729/repositories/public/processes/2"
    )

    process_checksums = {
        "tbln": "32452f6718d6634594a834e1f3ff9a23cfe69da58b3e10f25473a0720ccac8ce",
        "tbln_ew": "7be9c16bf19ba11002ae21ecfa453c209297165f93ea35ced45a49e9d4eb34e8",
        "tbqq": "96dbbdb2507a1d5b30a0eca5bbffd97b44a393853b561c40e4622b1d7afc77f1",
        "tbw": "bee2c631b69850af5ab8f242df12be0fcccdd2bff8494b3d0b59cf9315dc4148",
        "pptttt": "9d8c6845450dfb0589a283e5e740c7046374a624fadb91cdd758052a95513593",
        "pptttt_ew": "34e4f5367c84d84dc764baf4f19a933c1029b91845f180f11eca49e451f76fa9",
        "pptt": "ee02b3a260544889786bb2590a5af712d19b48d67d72109317c37877846b7da2",
        "pptt_ew": "aa427f0149051f5c8cd8c564d5027275d1efe5c0bcd5d17f4c05e5ef209437dd",
        "ppttbb": "23cbb44e5c6fc15851922f3f3909c7d422c13f4bc1c65b8095cb501ec44238b4",
        "ppttj": "f430752f26bfa519fad929da9b3b5bf6c2f3a0a49a9b959debbe195beacf65fe",
        "ppttj_ew": "f28aa16c57b23b78ee69db3551197cec4e652862791336535b352ae5fe0a0fb7",
        "ppttjj": "2d2ee44f8a6db4fdf8c00a50f834112c4e2f5f0c72e582c831bdd1b57a8ea1bb",
        "pptaj": "86aab45214f138bef6918125f8c261912d89033dec936dcf446741695155c44f",
        "pptajj": "821efe35f0ba9856874eddf8e50fbf2aaeac332abb89e7d094499ea4ce4b9791",
        "pptllj": "463cf0248d1c79c1b06bc96c23d99eb811c29af52491771a7f65d8cc1305211f",
        "pptlljj": "027e74cfaf64e7de28b65c330dc8336cf2c4916a162842c08ebcb773c1f1b0d5",
        "pptln": "2fb4b8103dd1caab3bb6c8e7034c49f6867a40282c205d737cfef9529a582f88",
        "pptw": "33b230f0ff3b974e83c876af44c0d8dc6b54e3fbe17efad3289100c636bea973",
        "pptwj": "865dfeca8bfb9a0ffa0114588155c2f912aede370946c535ba951365943befa0",
        "pptzj": "6fbe841b6a14b312e92b76adb45cf8fa43907f0234608325727e08c8695db40f",
        "pptzjj": "51ad6dc2d1a9433492e4f1f4c68ce5157afa6be9e76e5e5a343534352c757e37",
        "ppthj": "402d11a2fa5a008de69a7504093464434249cb8cd2e1b0e0ab76cb49509cf6e4",
        "ppthjj": "193e24a02e9bf31567e56fb064269383c6c9e8a59d70fe94d2c36c197edd7f4a",
        "pptj": "b3f1e36097ea4b02019fce4c89de6a8b12350770de4a44cffa2bade222552930",
        "pptjj": "b62eae22435c86c96d454debb7f4ce15e069fc27fce27e64840fa1a56e287a69",
        "ppjj": "7ceab0fb97ce5e7467aeafc526e88b632bd108300304252a4c8ad5f15961dfdd",
        "ppjj_ew": "90b1fbd5bb2f4cb053d4bae505c6e55a0a3e0cda457ac4186614db5c79a09a09",
        "ppjjj": "46f015310827c9390fca939c329a47a3bd5e82dda9f287b3cad3a64613166d08",
        "ppjjj_ew": "a29ef08f1be559cffc491c611a4e59278766aaa4a1aa8a1ed3caca97d1a5db2a",
        "ppjjj_nf5": "71ad1b0ee03e3f70d24280ae5d262085913870eb5694735a989280ef8029ef7b",
        "ppjjjj": "2dbf73590265b452017018e6f5d0b4750aca1161d44945cbebf4df272f941bd2",
        "pplllvvv_ew": "e81235faeeee3688985326381c9ec069967f4fec8d09a511afabf442d7ee3ecc",
        "ppatt": "03f7bad797d4444700e0d4e3f9694d246c34a709f6f16ba7f50d7dd14185845a",
        "ppatt_ew": "5612735d0550dc902527056d3997f3dd0ee4b1656ec7a61942dafa8572f0aa14",
        "ppattj": "701d3f5c55e76ac866eb6b25c1592efd971db8f1e0fedcb16e8ca269183b63bf",
        "pplltt": "dd4dce1f0f0788d03157ca0ec119330664b003a771def76564ec074ce2458406",
        "pplltt_ew": "3205bd8426ee0a42af038f77a76bf29c5056d87731f2744f46f003208086dcee",
        "ppllttj": "a0324fcbd0a48582696979c22439d41328a909ac0e56fc31e00a5dd36dde8aa3",
        "ppllttj_ew": "d7de8add96e90b6d1a1777a60f53f3f2042de92065aa89934e84d41527549b5a",
        "pplntt": "148a262d550fa3895ab333af0ed5dd7427a4839ad3252672957b20b651377f7d",
        "pplnttj": "21a5a39a9a494971652774bac12d7ed00a5147e568b6cc537abf6e22a3694cf5",
        "ppwtt": "9f220a2b1fac91fcc638100336fe8a43c43c22b3c7e03f87a27e08c261d0c3a9",
        "ppwtt_ew": "2572cdeaf5bd7be3d88ab254e59d5b038b70ad846467cf12f5c768938c8c967f",
        "ppwttj": "18b861bf0974a5c7252c559fe30c547bbf13660b160099e8d4f2f81a45510acf",
        "ppwttj_ew": "8f97dd8f0469996b6a667643cd856a51a7924ccd51dfe1c63785dfd960b5f5eb",
        "ppztt": "2680c2a29e48c41ebdffa3a3dd093489eb10149f13104f2cd0f1d7524c12a4e8",
        "ppztt_ew": "342731d21efe237980dc09ff1dc56fdfdb2295d5c2d784e627fe2a9ee6952e66",
        "ppzttj": "25a3c051a635c7706bd0a8477068dcd587f87a036a3a8a0802455471faa159f7",
        "ppaatt": "5ae6e43924fb1b40dd79c14be5bc5ae364589bc0c8eaed38c8bca044dc489b5d",
        "ppwwtt": "262ec374968f28cd47da20bf1a30ab67ce4a5db129313a9c672c471692d2ae24",
        "ppzatt": "d30dfcfe39078aa6c336a3cba8a1ca2b00dd2d7242a678be618142f1d6eb09fa",
        "ppzztt": "6e321286892d20f339eb4fe7b27cdbec956a092386c849a8d0538b831fcd69e4",
        "ppvvvv": "683bcfb22595e63b1ded41dbda277b47489023f55e513bd01ced518d3788009d",
        "ppaaaj2": "4de6852ffb20829902a11e15d24a797256669705f6f44cd786f06c78822e11e0",
        "ppllaa": "51878dc3fb957b9bfd8789c943c3309d196a276bbc279782bd5ed520fb4da4d4",
        "ppllaaj": "1835920007db58417cde39b573ec899e496be68206e078a70f98ab9a020f10a7",
        "pplllla": "97eb23a7755e6fde80ad6428471551f7c7bb9c00ff62c2caeb8833425392d131",
        "ppvvv": "ee4bd03aa96cab2639488de2aad411a92ebb9d4f6f69eefc57195e15bda98241",
        "ppvvv2": "8bfd65de3d5818dfd3c6e14db503a995aae14ad7620c9b16f63223264617453f",
        "ppvvv_ew": "da7f1f6e7d90e8e72b0a04c409feb653a852dcc4bfe95d3fce6e57d4b520461f",
        "ppvvvj": "35df1dcf6dd93824dfaa8bb59507d7677abe9a6c06e6902917591dd00297e09a",
        "ppaajj": "23cd6599cc8defefbad3518c3ccb9708af07fcad41bff312ea2b690f0ca047ca",
        "ppaajj2": "6c140818d7c6f570b6dd58f230a4f703aecfefdd569b84473446ea3b16732f70",
        "ppaajjj": "a40414683a26b69b97b6aec7f60c924aeea2bfe95d31e167b820c9c595b1f144",
        "pplla": "1fec354ad07f4598c2c5ad085e372a65f12a0512f44a6e4cd48be2dceb58c168",
        "pplla2": "d1306d34fc96ed8919af55e65b76547aafa74d8ee2a68947078a3d475722b42a",
        "pplla_ew": "65b40de920610970cfc6132c2c50d7808e1e0a27e25035f8debe6be8913dc32e",
        "ppllaj": "cb5f3657cf7f8d5a0e01602bcf7850ecbeb59410d0826dc76f637a463d4f3809",
        "ppllaj2": "3b5aeea45730ead4b21d9a869bf5eaa31b94b5b4c4c604840cd72bab42424cf9",
        "ppllaj_ew": "95239508d1ec548c8286640866d4c4c2b2c4385e32980366cbb08901060347ca",
        "ppllaj_nf5": "a54b739d85532a76e97e9e2f06fd29c9ba59589181b1a849d2f98e3ca72926ff",
        "ppllajj": "8517d493873136beb4580afb762265aa5cf86e3b8095a0f04d24af45f51aadd4",
        "ppllll": "a1af607503179ddc05e7c8322f07e1b7cfa9513bc5135e2366ec167759454005",
        "ppllll2": "62afc2db80f72d2021911a6b3050e31d70eff4e53a409ae3b8c4e8ed70775e04",
        "ppllll2_nf5": "f459897998232b4ff410f41c206ee3f82e3f4efaf4845420ac74fe9f01faf686",
        "ppllll2_onlyh": "ea3a387fe5b3f6dd929983305772839770e357add0067e30a88bc0e321a0967e",
        "ppllll_ew": "a727fd78a77c5cb666593fee1d6dd06cf617792852784cdd97389a6a9e7f4692",
        "ppllllbb": "493b148d9329c61356bca4e2b4b9a25dc1ac7b06708cce55e7a96f4e6bd3b051",
        "ppllllj": "c5f1970ea5c03fc01efa695157c7ee461de2d805773026cae1898083bf020d07",
        "ppllllj2": "9320f36e9547a9ef294c07dc4e399be3a06ab780fd9ab4c5683daf03bd3ab9ac",
        "ppllllj2_nf5": "e812ec8853bb8d2460e9e235df0f00575d238b659e8ce4806f680bd42c626eaf",
        "ppllllj2_onlyh": "b606603ffe0a7ca84e415f51e433aa11f4cc2944daa721f92aa462fc875c359d",
        "ppllnnjj_ew": "72e2a297a9a6fa7a3565210dabcedf7c310e5a46e9c475c13a10ea8549115461",
        "ppllnnjj_vbs": "05e7a9247924e31f8f62feb5e7fc8d49a2b6bf01941c0be558d87b97a31e073a",
        "pplnaj_ckm": "ef86f234af2f383a5d8348217145dc2a222581df4c6afc575f40fb8ae7fb6b41",
        "pplnajj": "09656b9eca4244676ddb10d6ae322a9cc843ec7ad9a9f1ed8136c4b57efc569c",
        "pplnajj_ckm": "15d64f7912656bb0737ca28e321b389641dc51147049ccb049c62f0d63de077d",
        "ppvv": "54c26469bcbd3d0c891c8ccf275f8436b6b38627e30d8f3fae5d5e3f9dace3ae",
        "ppvv2": "cf7286a93afb492c3116b46f4104eae3fb1066f7c860894035f1ae6afa54aa44",
        "ppvv_ew": "a36ec03d9720d052bc857c551335ce765a0a0bdd39bd246db03e53e3fd33dea9",
        "ppvvj": "f3bbc52e847cc30af9ae4a16bd54998aa6ffd8854c26afd815a9987029917132",
        "ppvvj2": "100ddf7ab391d3107631ad17d9466862e0467326565feb59d26eda90a4f098db",
        "ppvvj_ew": "343ce584983be73f8d533a88bd9932395263bdbb285da53963bf9e23da94e268",
        "ppwajj": "043582024767c247c9c5cf53137dc20bb91363e479947cfbc00519aa63ad06b5",
        "ppwwjj": "370b1ac01ae49034a317a1bcf3249cde28bcd6dbd55a47ca081f989c15eff85a",
        "ppzajj": "7513f27df17ac8fb4fb1bc77781c779ed5e6ab99e650c77d487eafcbc03e5aac",
        "ppzwj_ew": "74a74ceb0907b29fd2b5a2faa12475f06ce57150232051461fd2f4a0fcc32662",
        "ppzwjj": "a86537479591adf8735755f3fc0f05473383a1f2dab4412f9f56e970584ab6c3",
        "ppzzjj": "a1a9c26a953fe329c3034bfa40510407b74bdc9b6c8d2561ed33d587cb931627",
        "ppajj": "d053c4122e7b182f20f4957ca0981b4b27589bf3c46ed619a9a0122bb09927d8",
        "ppajj2": "4e373467cf3d6d0fd45b7470c5af7ff178d8a7ba6d7701156daaf8a71dd41e90",
        "ppajj_ew": "a76e4d6bff327217bd98027d00852265499d25c599072a572d3a163d5bbeb338",
        "ppajjj": "cfb983d3ba3d09ae6d81d761e7fa408d65a4ad6edb094d19f7b7f7204bc3cb91",
        "ppllj": "ce9ec017351715e4d7d641b92704ffb364f8d8afa4f41a8d2abefdfc566bcbe0",
        "ppllj2": "fa4dbe74447aa6b46cf9434f5cae0a72136e5d8b4d7160a4acc3016ecac25fae",
        "ppllj_ew": "34aac3c0aa4319666042ae14ea935fbd2c8b16a65fdf17d941c4af1ddec4f1ba",
        "ppllj_nf5": "07ede73325c1a0118f39569c11bafb72adb593eb5f4d993c836330d2fdbe14a5",
        "pplljj": "8a2c1d38a405523743a930e5c5627592af71aee125dcb6390dc522b44aa002ef",
        "pplljj_ew": "fff915cf770e0cc541d669de66f82a8f32f1f3f5080f5d0c5310bb12d2eb9ccf",
        "pplljjj": "c98ad025e1653b5e044b386609acff19b4ee3dcefc1f8f34ab9002abcd12020c",
        "pplnj_ckm": "9a0cae2dc97e1f95e3908b21060de35b025b1c9914f653b0348193fda5f48996",
        "pplnjj": "87b6a87d7347dee506944250b5a26019cf93fc5143b36b0a6536e4218c8ac7df",
        "pplnjj_ckm": "0700f425229ef45d3279a9dba88b064c8196887ac08af7cfc9de1ca62b0494da",
        "pplnjj_ew": "177bf43e3b46e0fd4ec031bbcbd2ed62d1dbb4df94bd0fb966e84edd03fc63ac",
        "pplnjjj": "d6859e63817ea07b322ab49bf838c93f13eb4212c2001a527dc40ed76f059838",
        "ppnnjj_ew": "9ac9aaea78f72d0de5b24d9dd2bdc3b232db62188d58181869f74a0be593aa53",
        "ppnnjjj": "22a79df02ca5dbd69cb0154b407d7087bb8dd4ee54b9226841a388be17d2154a",
        "ppvj": "89155981362591b24321c6d411ecffe4f898db5e02c104d3fcaf10d02a9bb838",
        "ppvj2": "2b4f9b41dabee94111a425e26b4009c9ce21354e3b89cb0157561fff9958bf81",
        "ppvj_ew": "6dd947b0a10c03c909c852c43e4c371134c53bac8b00ffbeda18e199fee7083a",
        "ppwj_ckm": "7f7f46ea5d0b3ccf270ec905f8402fe100190635a65a48991210ef71877c5bb0",
        "ppwjj": "41dc498c11314f9f9a548b09d8d6e3e24dd2d8d1071e65a8b9ae7a865e248b30",
        "ppwjj_ckm": "f21145fdb82dde01a5b66aaa33c0d8800b81e9801d8642af26a2826681cba53e",
        "ppwjj_ew": "d8d83e7e1ecb3167b80a74112c15b5d7ec012d181338d27aad2d3e8046201dc7",
        "ppwjjj": "dc67990418f64c77c7d1b6a8602af5327e6c5296ad403cad65739298dae1f703",
        "ppzjj": "ceece84b16f7c216a85de3be3334dd4d47a9e3c41170c0f93a3694268a61f0b0",
        "ppzjj_ew": "416bb248f739322a141f968e511900a9433d7959712ea98315013afa3e1b9451",
        "ppzjjj": "0a86ea61f58e239c3eda522ca66b0c15da0ea058b27153aa4c0397441ff6f45d",
        "pphtt": "34e9124e4048f6f9053b8f57ab9caf65a3ddabf86345eb0e58232ffd3da575d2",
        "pphtt_ew": "316786e9dafc45cb0766a7cf0095c8f96d248b26c726c80ae64346953c271274",
        "pphttj": "ea561f35b907785b541891e012f8ce8df9847f3ab51b81a3ceb78c41ef3fff7d",
        "pphlltt": "366e3cf775c6b118bf36ff2dfde463d3c163c9334675b674c758fba8578e533f",
        "pphll": "6dbad1cac00e3d1c17e4450e1f0465ba94ac5c4469537ba50db7297e29032d2d",
        "pphll2": "19320089535fbffc3fae392479367be2e5a692658d62a5c4c12ebf49dc74c1fc",
        "pphll_ew": "02980549846cd5658dabfc99d2ba7be4225a420073312e2567d3d06c4d290742",
        "pphllj": "b5e5c2e9c5552d8b74ac0dd69ce63b5d7d37720bce8afaaa4395374f06f6b789",
        "pphllj2": "3cb574359f78664b2ad87d5168c4834b0664599ec3cdb2e7b45a389e39062b14",
        "pphllj_ew": "6d47651cb441e7efac1fa0d27490ee7668dcf0a15b4d759bfaeaf312f4d1416e",
        "pphlljj": "4b2e071ddd8ef1db1a71ec05756beb7af52c8b0602679cbb79f9b23dfe67e109",
        "pphlljj_top": "4c68671a3834312751d7f6d83f39d6d4928a4a485e70b7cf7d0ea511109a539d",
        "pphlnj_ckm": "ea31dcc8ef271fb181cd8156a98f42672e8259e3369a3c5a6e61ba010f09d4ca",
        "pphlnjj": "830b510a996c91265d39ed2292b85fade2629f6cd8433ab8671d4a4033000b06",
        "pphv": "aa5614a68526cf9a95f0c69a7072e9074e8ce45ca3e3aa1cb38027308b644a3f",
        "pphv_ew": "bdd1746ac9344205f62055ea73ed1cc1ba0c4cf78ebcd4be0ae33100411a65f0",
        "pphwjj": "36737032d594065c451b9ec25006f6bf074759bb8ea4fc35743d638c6d820aed",
        "pphz2": "df574f5e43a79e09c45a46ea24c6ae94897ab7ba4ab2adbc2d5d592eb43727c2",
        "pphzj2": "9117754e1b4c3799808513fd3dd0614d1688d3593bac2a3bd45afb223daf3555",
        "pphzjj": "8aee606c4d7cfd0e8597960bb4cb065cd894473bb0f0d3b2d892e777662f6d91",
        "pphhtt": "0c8d25e09b66c97ce0f8a6cf359428ee00d55e580b9e7527d2a6d22bdabafb07",
        "pphhv": "0b810e88e12591e5d34cb75b8cde15b70abc37c8d242bf83e6897093d926f0bf",
        "pphhh2": "35f6604a0ef4939736b088a652ded8dde7be37c7eda149403d44562c298b0154",
        "heftpphh": "5553b1df857e99ca4282d7e5a42a397fe37651651bdee2871fbae11fa34491b2",
        "heftpphhj": "31c96873e3248eb4f624e5b56cb1ac261e44dee9184fd12693c7c0dba77824a4",
        "heftpphhjj": "2b4904c10d6e50a2a43e1a2231818c95382eee29f01b00b757cf8e54d0d5a0e0",
        "pphh2": "3ab3ffbf862dbc61a06f941eabdb1b65b5028a88418b659ed6eb4d262c4d9903",
        "pphhj2": "5ad507c8b8bcb6e52b7a9ad285d2970599babd4fe98ab2b05a6ddc9b3da3a225",
        "pphhjj2": "4b4a38c778044e07feffea02be1a2cef2c98446758c6638f13cbd65f9f86c1e4",
        "pphhjj_vbf": "a3b94c6ef79863e41971ba3ce2b52bf597e0f228ba7aafecf42277a93078be54",
        "bbhj": "a1a7b5dd20461510995514afbee398e7c3a5687d6ce7f61702f49d66eb96d658",
        "heftpphj": "2c3a3c1760c406bf50269b8815de7ba46f9b71478edca75f76ed5a3e19dc345e",
        "heftpphjj": "e931fcd7ed3b73c9618cd708b6987b5eeda805331ef3ff8691d007133574df8f",
        "heftpphjjj": "c381f00a6f341ccfc180aa1432a81a982bc071a624d8971b11045511a5ee61e0",
        "pphbb": "d33e538dcb6401f0f69fceda4adc4e4b94a801d52a28bb6e8a1bbf877a8f72a4",
        "pphbbj": "081855b414831c40459b9ac09424618d572636c01a618a5ba5000a5cfc399409",
        "pphj2": "9c77baa13e311b5316d3027dd00e0197a72bba766e6e85798ce6fe929592f5d2",
        "pphjj2": "295bcfe9ac6d27bb5f9f4973b03e5cf61a5f0b2a36b5e4f0cb83526c9913ae2a",
        "pphjj_vbf": "002ff7db659ab5ea73ac384e66936f02ebacd3efdc2d328fe5eebbe91da432c7",
        "pphjj_vbf_ew": "1eaa946da52b7711241f6ac53f9c24c3709b7fc2426446a504376268893591bb",
        "pphjjj2": "53eb7252136f7441997cfeddd2dcc2678c816ad1df4609cb4833a499e39b29f6",
        "eetttt": "830f2eca12cdf080abb327b063bb65021752e9032c83b71fd6845f0a2359f06a",
        "eettttj": "1433aaef63dbc4b161f74725a7fb53a13262aa8f748d5fe4dadcca29802bdd1a",
        "eellllbb": "df79e70f9bbc280b9dd630344a75613fe361fed03b273b91ea664a74618a78d2",
        "eett": "a3254dcec102d303d080260f49e23a0c3e800452adbdbca1477b8e39a46b07c7",
        "eett_ew": "c96581988ea8c1bfdd8c2241006dc5cb5c45694d3f52fff276e244656a181e80",
        "eettj": "ed433737938da157a9af090e7d3a18c7bb40ef4231e9cf96482475750c42e036",
        "eettjj": "f440288ade4ef3c38a5bff8ce0589c4aa16b0a7a59c10c098cce4e39ede3a78d",
        "eevtt": "7bfe087d80f4be255a8af7ac7cfc8956962a01a5ed367ff793d1afdf8abec8f1",
        "eevttj": "196b22b62b65dc8f66b1a2d75f6ecff6938f5072e6fcf3da049bc021529201fe",
        "eevttjj": "70e177ca7df96f30d39e9e17eb6ee91f1bbee93cec7e43edd3c054fbcb63b915",
        "eevvtt": "84f4f437fb37a499ad3e7e4ddb0070f9bee817a9292b1407ec2519c9be213b65",
        "eevvttj": "33231be83de8ad68654a2658919ac0acff364aa0ee4c67fed54e5d352ab4e015",
        "eellll_ew": "61cb30c6806caf994af99371ea5b3de69f7ce4fb3e8e37cce68905ac858addbf",
        "eevv_ew": "709324b759e12d01f5bbb06485140a05ed38ce46702d95e109e33d7db1d15d55",
        "eevvjj": "e482170d0517f5f6138b256291e19f01d6e978d1a5206ec8e8b8da47f153b74f",
        "eell_ew": "99cd603c6b3eeda7dafcebc16ec964d9886b2306447ced52d32754544526a1f3",
        "eevjj": "f908a3f4104155ba4e6128b115e0088e2a927f74d31cb09eac6e1c6b58aecd81",
        "eehtt": "cb6037e011bacd78327cd5d8b5b8d127398c794055bd46a9ce179dd867d4960b",
        "eehttj": "9fee7583b48fdbe32c83c4701e8a5116f8c0045539e62fab8f9f59ebc84c072b",
        "eehll_ew": "788dce6638bca9a0c0446ac43b413e753c09dd3f3da165f0809bf4a0312b8050",
        "eehvtt": "f73dca8604ec186d972fd06f0b6f37512bf0b50f4f194b41829e43d74e916c1e",
        "eehhtt": "0128841cf1ab481597b1e0bc002608d4147022607e4cc7ff8f94686edb237f7f",
    }

    # Contents of lhc.coll in the snapshot above, with aliases resolved (e.g. ppll -> ppllj)
    lhc_processes = (
        "heftpphj",
        "heftpphjj",
        "pphj2",
        "pphjj2",
        "pphll",
        "pphllj",
        "pphlljj",
        "pphlnjj",
        "ppllj",
        "pplljj",
        "pplljjj",
        "ppllll",
        "ppllllj",
        "pplnjj",
        "pplnjjj",
        "pptt",
        "ppttj",
        "ppttjj",
        "ppvvv",
        "ppvvvj",
    )

    # Not in the upstream index of the snapshot, nor in the older snapshots 250704 and 250716
    unavailable_processes = (
        "heftppllj",
        "heftpplljj",
        "heftpplljjj",
        "ppllllj2_nf5_notridr",
        "ppllllj2_nf5_sr",
    )

    variant("compile_extra", default=False, description="Compile real radiation tree amplitudes")
    variant(
        "processes",
        description="Processes to install. See https://"
        + "openloops.hepforge.org/process_"
        + "library.php?repo=public for details. The collection all.coll is "
        + "downloaded by OpenLoops at build time, without checksums",
        values=disjoint_sets(
            ("all.coll",),
            ("lhc.coll",),
            ("lcg.coll",),
            (*process_checksums, *unavailable_processes),
        )
        .prohibit_empty_set()
        .with_default("lhc.coll"),
    )

    variant(
        "num_jobs",
        description="Number of parallel jobs to run. "
        + "Set to 1 if compiling a large number"
        + "of processes (e.g. lcg.coll)",
        default="0",
    )
    depends_on("python", type=("build", "run"))

    for _process in unavailable_processes:
        conflicts(f"processes={_process}", msg=f"{_process} is not available upstream")

    # Channel database, used by dependents (e.g. sherpa) to locate OpenLoops
    resource(
        name="channels",
        url=f"{process_url}/channels.db",
        sha256="64811f294bfac39bcf6f722b061dd1cc322e9d2882976a4cde1f47d486f4845c",
        expand=False,
        destination="process_src",
        placement={"channels.db": "channels.db"},
    )

    for _when, _processes in (
        *((f"processes={p}", (p,)) for p in process_checksums),
        ("processes=lhc.coll", lhc_processes),
        ("@2:2.1.2 processes=lcg.coll", read_collection("sft2.coll")),
        ("@2.1.3:2 processes=lcg.coll", read_collection("sft3.coll")),
    ):
        for _process in _processes:
            resource(
                name=f"process-{_process}",
                url=f"{process_url}/{_process}.tar.gz",
                sha256=process_checksums[_process],
                destination="process_src",
                placement=_process,
                when=_when,
            )

    phases = ["configure", "build", "build_processes", "install"]

    def url_for_version(self, version):
        if self.spec.satisfies("@:2.1.2"):
            return f"https://openloops.hepforge.org/downloads?f=OpenLoops-{version}.tar.gz"
        return f"https://gitlab.com/openloops/OpenLoops/-/archive/OpenLoops-{version}/OpenLoops-OpenLoops-{version}.tar.gz"

    def configure(self, spec, prefix):
        spack_env = (
            "PATH LD_LIBRARY_PATH CPATH C_INCLUDE_PATH" + "CPLUS_INCLUDE_PATH INTEL_LICENSE_FILE"
        ).split()
        for k in env.keys():
            if k.startswith("SPACK_"):
                spack_env.append(k)

        spack_env = " ".join(spack_env)
        is_intel = self.spec.satisfies("%intel")
        njobs = self.spec.variants["num_jobs"].value

        with open("openloops.cfg", "w") as f:
            f.write("[OpenLoops]\n")
            f.write("import_env={0}\n".format(spack_env))
            f.write("num_jobs = {0}\n".format(njobs))
            f.write("process_lib_dir = {0}\n".format(self.spec.prefix.proclib))
            f.write("cc = {0}\n".format(env["SPACK_CC"]))
            f.write("cxx = {0}\n".format(env["SPACK_CXX"]))
            f.write("fortran_compiler = {0}\n".format(env["SPACK_FC"]))
            if self.spec.satisfies("@1.3.1") and not is_intel:
                f.write("gfortran_f_flags = -ffree-line-length-none\n")
            if self.spec.satisfies("@2.1.1") and not is_intel:
                f.write("gfortran_f_flags = -ffree-line-length-none " + "-fdollar-ok ")
                if self.spec.target.family == "aarch64":
                    f.write("-mcmodel=small\n")
                else:
                    f.write("-mcmodel=medium\n")
            if self.spec.satisfies("@2.1.2:") and not is_intel:
                f.write("gfortran_f_flags = -ffree-line-length-none " + "-fdollar-ok\n")
                if self.spec.target.family == "aarch64":
                    f.write("cmodel = small\n")

        if self.spec.satisfies("@:1 processes=lcg.coll"):
            copy(join_path(os.path.dirname(__file__), "sft1.coll"), "lcg.coll")
        elif self.spec.satisfies("@2:2.1.2 processes=lcg.coll"):
            copy(join_path(os.path.dirname(__file__), "sft2.coll"), "lcg.coll")
        elif self.spec.satisfies("@2.1.2:2 processes=lcg.coll"):
            copy(join_path(os.path.dirname(__file__), "sft3.coll"), "lcg.coll")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # Make sure that calling openloops picks up the scons that is shipped
        # instead of falling back to a potentially unsuitable system version
        env.set("OLPYTHON", self.spec["python"].prefix.bin.python)

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        # Make sure that calling openloops picks up the scons that is shipped
        # instead of falling back to a potentially unsuitable system version
        env.set("OLPYTHON", self.spec["python"].prefix.bin.python)

    def build(self, spec, prefix):
        scons = Executable("./scons")
        # Generic libraries only: neither generate nor download process code
        scons("generator=0", "compile=2")

    def build_processes(self, spec, prefix):
        mkdirp(prefix.proclib)
        install("process_src/channels.db", prefix.proclib.join("channels_public.rinfo"))

        ol = Executable("./openloops")
        processes = self.spec.variants["processes"].value
        if "lhc.coll" in processes:
            processes = self.lhc_processes
        if "+compile_extra" in self.spec:
            ce = "compile_extra=1"
        else:
            ce = ""

        # Compile the process code staged by Spack (0), or use the OpenLoops downloader (2)
        generator = "generator=2" if "all.coll" in processes else "generator=0"

        ol("libinstall", generator, ce, *processes)

    def install(self, spec, prefix):
        install_tree(
            join_path(self.stage.path, "spack-src"),
            self.prefix,
            ignore=lambda x: x in ("process_obj", "process_src", "README"),
        )
