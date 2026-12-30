# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import subprocess

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Mapl(CMakePackage):
    """
    MAPL is a foundation layer of the GEOS architecture, whose
    original purpose is to supplement the Earth System Modeling
    Framework (ESMF).  MAPL fills in missing capabilities of ESMF,
    provides higher-level interfaces for common boiler-plate logic,
    and enforces various componentization conventions across ESMF
    gridded components within GEOS.

    """

    homepage = "https://github.com/GEOS-ESM/MAPL"
    url = "https://github.com/GEOS-ESM/MAPL/archive/refs/tags/v2.33.0.tar.gz"
    list_url = "https://github.com/GEOS-ESM/MAPL/tags"
    git = "https://github.com/GEOS-ESM/MAPL.git"

    maintainers(
        "mathomp4",
        "tclune",
        "climbfuji",
        "AlexanderRichert-NOAA",
    )

    license("Apache-2.0")

    version("develop", branch="develop")
    version("main", branch="main")

    # Remember if there is a new ESMA_cmake, to update the resources too
    version(
        "2.75.0",
        sha256="bf96673fe14a8b23d2e036d41b4b52fa22059876b2671c27301fe4169983d530",
        preferred=True,
    )
    version("2.74.2", sha256="d751be54bb535374ffdbb33e3b79a876bb4aef1e9409ab006a00a106528a2660")
    version("2.74.1", sha256="c7a221b1b049079804956292626e902d1d26a2affa577a523cb2d32d7636db10")
    version("2.74.0", sha256="d6d1e21c04735f830528f1c4a0a196399a2aacbc82ea3a616d48eab7f7ef67cd")
    version("2.73.0", sha256="1f35304f1717ddb68f12be50c51332eca8aee408478ead314d1d143cb58fdef5")
    version("2.72.0", sha256="2eae091ba86fc0e4cdc1af3e8d942d2e5f728bd7f24840d6119961031b481784")
    version("2.71.0", sha256="0f763e1b74d227a06eff16daeb8d86425d75597f299d35cd3453a32f5c4864ef")
    version("2.70.0", sha256="c31a390f39260ef25620c9d0367dc111e354d1f3e83157209ee2aca03249d804")
    version("2.69.1", sha256="d34ba656c06a1ab0f306e22a8615a694f87c24626fc4cc8da3fe6f19fcbf3a4d")
    version("2.69.0", sha256="ba5d08dbcfd6765955b19d944748d93506df649c59781e7307c14ca2ef613d92")
    version("2.68.0", sha256="ccba8339569d4a8f64fd2435bcde1b09a41c6a54aae798eb8d4cc44a30e2a495")
    version("2.67.0", sha256="fb8899c13fdf5145f16745a8ca6f88807c7a39423e17f745663d719348fc05e5")
    version("2.66.0", sha256="2b64472177119bcf91e3f39ebc3f253b3de54ea10b687e58d3fb0f9b2db1ed86")
    version("2.65.0", sha256="94cb2fd2432aea4e6a7231a02efd89f85928c52e3fd17ce7db4a359952899935")
    version("2.64.2", sha256="8e6ab418d5ab468ab3751dc277351a42ee87f6e0eee3ef13fef29062cd773c2d")
    version("2.64.1", sha256="205eac5600c223aa59e359f5b75a462a03302d58e7294f98fb87f29d544ef5a8")
    version("2.64.0", sha256="dab66884ca459c56b8bc2199fe334fd5ada131c4f66f48b2ee44965d3dbf90f3")
    version("2.63.1", sha256="c91cf72bc4bf48a52f12a2356ace0ba59463cbe36060ecacbac9193d99233306")
    version("2.63.0", sha256="5a170980e114d94cc1249d328b166e2048bfc1081a52323d81e2294fb2f08742")
    version("2.62.1", sha256="6fa0d5eb3d9ea620ca6ed8ad6561b0ea445517c69ad21451137d0bb65c7dbede")
    version("2.62.0", sha256="5973a8cac75c55fcc0f4c5256f7d485ab99d2a52ff42d4359ce8d0f3f94d9133")
    version("2.61.0", sha256="bb768fd60214d5b6fe6120e08a5ebd869f576392a3252a4715fd7c32d0dea97a")
    version("2.60.0", sha256="470f4da9cc516fdf8206dbc84ab13f53792f3af5e54cd5315ff70d44e5700788")
    version("2.59.0", sha256="a1137bf62e885256d295c66929cd77658a559f88dbed4f433544f432c5c7a059")
    version("2.58.1", sha256="176c7baccd0182e353184808b1048baa6100d8700ca532e0d02bea6ae5771aba")
    version("2.57.1", sha256="ba5c2f3e5c084144665bdb883c89a067fe9554a94a5a9918532ce49bc43b008c")
    version("2.57.0", sha256="6991e6b7521842c9c94b549dd0fed778e8b6dad1201708aad3193c274597e36a")
    version("2.56.1", sha256="f2c1f5d9c088fee029fa8358a382544288f3081e922e164feb19e671d106eefd")
    version("2.56.0", sha256="9efdbfb87b7ca8d31f4be241a9db260612310e01930681565bfdaf869090a7e8")
    version("2.55.1", sha256="eb8bbb42a9a488155bd38f9bc6f6863b8a0acb210852ee71834f160958500243")
    version("2.55.0", sha256="13ec3d81d53cf18aa18322b74b9a6990ad7e51224f1156be5d1f834ee826f95c")
    version("2.54.2", sha256="70b7be425d07a7be7d9bb0e53b93a372887a048caf23260e0ae602ca6e3670ed")
    version("2.54.1", sha256="2430ded45a98989e9100037f54cf22f5a5083e17196514b3667d3003413e49e1")
    version("2.53.4", sha256="da38348a72fcbaa2b888578bfa630ab36261206136d33700344ed6792f9f9aeb")
    version("2.53.3", sha256="32e9f21e1fdb83a5a59924f498a57e5369732c21eff9014f35052be0a2fa6d6c")
    version("2.53.2", sha256="0f294a5289541b0028773f8e5ab2bf04734ec09241baa5a3dcea0e939d40336f")
    version("2.53.1", sha256="8371a75d4d81294eb9d99d66702f8cf62d4bd954cec3e247e1afae621b4e4726")
    version("2.53.0", sha256="68c24e6c0e3340645b1fb685972c96ef80746d5a289572c9883e520680708ebe")
    version("2.52.0", sha256="c30be3a6ed3fca40aea903e10ee51e2fb50b4ef2445fdc959d4871baf3c20585")
    version("2.51.2", sha256="f6df2be24d0c113af3d0424b674d970621660bf11e59a699373f014a14d0716e")
    version("2.51.1", sha256="337dba3980de1d5e603361ecf8f001c5bf99d0addecbeb5c207f3604183ca623")
    version("2.51.0", sha256="56213d845f5287e599213aab1dea60bf6b64c29cd8093313639304b270c45676")
    version("2.50.3", sha256="506f73d511b6a63645bbf953bf04f663da06f5069cb559340786e9fe8eeb170f")
    version("2.50.2", sha256="1c72f8598cf01bab6ef30c1f461444ba5a13f55c61164b7b3c15efb0cd1096c0")
    version("2.50.1", sha256="26dd7a3ec82d484d60a559bb90a20ad9a2a717af52c25b6a752dd971aeeb5075")
    version("2.50.0", sha256="12282e547936f667f85c95d466273dcbaccbd600add72fa5981c0c734ccb1f7d")
    version("2.49.1", sha256="975e349c7ff8be65d4e63f2a6adf74ca96127628505dbce16c7ba7a3901edc70")
    version("2.49.0", sha256="fdf4d48bd38abd1059180b123c5d9fdc2781992c783244ddc51ab0f2ef63dd67")
    version("2.48.0", sha256="60a0fc4fd82b1a05050666ae478da7d79d86305aff1643a57bc09cb5347323b7")
    version("2.47.1.2", sha256="ae9032b4c833887b9ddc932ea9eb7e59e713829f6c39f3152fee4caf2f3ba21f")
    version("2.47.1.1", sha256="9553e91e0325dfe57856564e9970b3871069f902fb109fcced6ad87151f95be7")
    version("2.47.2", sha256="d4ca384bf249b755454cd486a26bae76944a7cae3a706b9a7c9298825077cac0")
    version("2.47.1", sha256="ca3e94c0caa78a91591fe63603d1836196f5294d4baad7cf1d83b229b3a85916")
    version("2.47.0", sha256="66c862d2ab8bcd6969e9728091dbca54f1f420e97e41424c4ba93ef606088459")
    version("2.46.4", sha256="f0c169254727d61bfc83beb3abd14f2562480c4cdbd2ad5bc1fe0419828a0ac2")
    version("2.46.3", sha256="333e1382ab744302d28b6f39e7f5504c7919d77d2443d70af952f60cbd8f27e7")
    version("2.46.2", sha256="6d397ad73042355967de8ef5b521d6135c004f96e93ae7b215f9ee325e75c6f0")
    version("2.46.1", sha256="f3090281de6293b484259d58f852c45b98759de8291d36a4950e6d348ece6573")
    version("2.46.0", sha256="726d9588b724bd43e5085d1a2f8d806d548f185ed6b22a1b13c0ed06212d7be2")
    # NOTE: Due to issues with CMake and ESMF, versions 2.44 and 2.45 of MAPL were not
    #       correctly installable with spack. The versions are still available in the
    #       repository, but we are skipping them in spack. There are references to these
    #       versions below in case a 2.44 or 2.45 spack-compatible version is needed
    #       and changes backported.
    version("2.43.2", sha256="966130931153a9a3974ad6ae011d1df194e057cb82301c8703ef69669b9f27ba")
    version("2.43.1", sha256="62b7a8c438c960e47b83d9835cb37c7ce25f617d648f2affe9961b4a6e638abc")
    version("2.43.0", sha256="1be99d64ca46001ac94f7db3607c345e144976dc34fe184e734e212bf3955d01")
    version("2.42.4", sha256="f6b643cc45f2dc55df96a316c84d84ace341bb6e06f81f83b5de258d9978b3d4")
    version("2.42.3", sha256="4ccac684dcbbca36cd7b30cb1515b52f05d7c06ca93399e60ccf42726d147018")
    version("2.42.2", sha256="cc70be57942a3d7f7a53d4762cb972cebcb9ae1737be7e03f195e4d4eefbc68a")
    version("2.42.1", sha256="78fdcc17f99f525feded05fc360f5b76e6f2c07057e0b16ce3177da2a534dc33")
    version("2.42.0", sha256="9b6c3434919c14ef79004db5f76cb3dd8ef375584227101c230a372bb0470fdd")
    version("2.41.2", sha256="73e1f0961f1b70e8159c0a2ce3499eb5158f3ca6d081f4c7826af7854ebfb44d")
    version("2.41.1", sha256="2b384bd4fbaac1bff4ef009922c436c4ab54832172a5cd4d312ea44e32c1ae7c")
    version("2.41.0", sha256="1142f9395e161174e3ec1654fba8bda1d0bd93edc7438b1927d8f5d7b42a0a86")
    version("2.40.5", sha256="85b4a4ac0d843398452808b88d7a5c29435aa37b69b91a1f4bee664e9f367b7d")
    version("2.40.4", sha256="fb843b118d6e56cd4fc4b114c4d6f91956d5c8b3d9389ada56da1dfdbc58904f")
    version("2.40.3.1", sha256="1e5a9d6a84d23febe826b1adcd2c2b1681bcc2e61c2959a8bbf4756357e22187")
    version("2.40.3", sha256="4b82a314c88a035fc2b91395750aa7950d6bee838786178ed16a3f39a1e45519")
    version("2.40.2", sha256="7327f6f5bce6e09e7f7b930013fba86ee7cbfe8ed4c7c087fc9ab5acbf6640fd")
    version("2.40.1", sha256="6f40f946fabea6ba73b0764092e495505d220455b191b4e454736a0a25ee058c")
    version("2.40.0", sha256="406bc63407ced3cd0cb147f203994fd4d14149fa3b909280ee1e0b2b549e732e")
    version("2.39.7", sha256="f0b02bf3dc1c77dba636f95020e4b858da03214711d3a50bc233df277698755a")
    version("2.39.6", sha256="3c1a838b445c5ae5c80d6912033495a9e696257c6113aead4a13755b6a242883")
    version("2.39.5", sha256="42afac883793cb0f2f40ed2c51bfc9f116803299168cbf055a83b33934d3f6c2")
    version("2.39.4", sha256="681842fda70f21e2b2743b3bf861ea2674862c322b885e69c6c2c926e0f5d09e")
    version("2.39.3", sha256="693310aea86bc3e00aaf3d7230eddee2ab0a994e6a55f857f780230e6b47c7d4")
    version("2.39.2", sha256="7a73a73b51852c988e89950a629201221261466d0b810c686423b7ced6ae491e")
    version("2.39.1", sha256="eef783622c8d69bcdcede427760d994906343c5b15a9f020ed45231e9a312192")
    version("2.39.0", sha256="c6ae4558597fe31c1efe18d9a8fc862a89656c88c02098a01fb40d38782e6fa3")
    version("2.38.1", sha256="4bff1077a12da2c63d7ee7b4dc829984dfbd4e84d357595933100a9fd8dd4028")
    version("2.38.0", sha256="bdfd46a348e776356c2cd0e776861dfa7a484a0075a7ee4066364452e4947e8b")
    version("2.37.3", sha256="48f8972605d7a6f4c75b4fe2b0d597c2269210ee6ca65513629891bea5f8e9a4")
    version("2.37.2", sha256="c156383a75b3b8cb57309e03683ae5ad8da7cd2701ee2a1d63226903d75b81bb")
    version("2.37.1", sha256="d68374d1cb8a8a0cc9c1fb018e8d1d81c9efa29c6ccaccc438023ec3461f83f2")
    version("2.37.0", sha256="ae53d58436d74fa40e3a5a743af9bcd6588a4590c0ef0a57c8317f4c7366b62b")
    version("2.36.0", sha256="0dc6c0e4240ae0db31cc0d58ed0f08f568b073710e5722b292bbe0e8ce9b6786")
    version("2.35.3", sha256="079b97a58f3728e5c9fa2a5dffb872496551a79c1cc544f215f2b0a63c708606")
    version("2.35.2", sha256="12d2c3fa264b702253e4792d858f67002fa04ce1c60db341803bc000abb3b7a2")
    version("2.34.3", sha256="8b750754cf5823771f2149d50f9aef585bcf194ca4635e1807c302d4020077e9")
    version("2.34.2", sha256="e46a763084027fe0f326d515e0648b814a82720948062405e03046531f7bb948")
    version("2.34.1", sha256="d2a504f08a4b416c3993d59630f226925bdaeb71488a1706decc49893dc8bcd0")
    version("2.34.0", sha256="4188df84654beed5c7fc3a96a3fb19289ebfc4020c4e14d52088d2ead2745f73")
    version("2.33.0", sha256="a36680d3186cd0399240e9739f5497310bac3f9563f55f77775acf53fa5491bb")
    version("2.32.0", sha256="f0eaec4b6d2514516a77cf426b656655d66f2e0801e639175dddfbd0648997f3")
    version("2.31.0", sha256="dcee4f0d02cc56c29437ab0dfc2f1ae78acce3af84630a55136f8e3626ce36c9")
    version("2.30.3", sha256="52bf65fcd5530079dab32ad1127fbaed940e218a99a89ac5bc8f8330b2094962")
    version("2.30.2", sha256="508b6d0e42593dbedbbb2524bafe7340be7306f80479fde2e4d55868a29753e7")
    version("2.30.1", sha256="df691ac12422184f05f37cb926541d18577ce129e0d6f10e91c90c3922bff572")
    version("2.30.0", sha256="71c469d4618ae97813f784208a102a38c4a30d5ff6301c08cb4fdbd1b1931202")
    version("2.29.0", sha256="aeca5258bc88526895715e3fd3604d43916b5143e948866fea4c1a608120598d")
    version("2.28.0", sha256="3a1f0c9b8b5a1932b2f036deb5463ddbef58a472ee4759c6cc3a4a871b8fe613")
    version("2.27.1", sha256="1aeca20b49729d0212bca764510cb069839d1f2b702c46c8b29a6b2535b2052c")
    version("2.27.0", sha256="a322257522f7fb2768668c02272ae8246ba4be81aa41d8015ce947ba871ce3fb")
    version("2.26.0", sha256="4ef9a1eeffc0521bd6fb4ea5ab261e07d3b5a46f0a6c43673ee169bf0d624bb8")
    version("2.25.0", sha256="f3ce71004f4274cedee28852cc105e0bf51a86cafc4d5f5af9de6492c4be9402")
    version("2.24.0", sha256="cd15ffd6897c18e64267e5fa86523402eb48cbf638ad5f3b4b5b0ff8939d1936")
    version("2.23.1", sha256="563f3e9f33adae298835e7de7a4a29452a2a584d191248c59494c49d3ee80d24")
    version("2.23.0", sha256="ae25ec63d0f288599c668f35fdbccc76abadbfc6d48f95b6eb4e7a2c0c69f241")
    version("2.22.0", sha256="3356b8d29813431d272c5464e265f3fe3ce1ac7f49ae6d41da34fe4b82aa691a")

    # Versions later than 3.14 remove FindESMF.cmake
    # from ESMA_CMake.
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v4.56.0",
        commit="65f797901b57f2ce2fef89e11b8a5333c1e6a831",
        when="@2.75:",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v4.54.0",
        commit="5f8be79be1dcd9275ca07199cae6b482e7652829",
        when="@2.74.1:2.74.2",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v4.52.0",
        commit="9833af50b572898eaf0e534ae6c212fbae20b863",
        when="@2.73:2.74.0",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v4.48.0",
        commit="30e1c0c4193b26f5e7f0cea760c1980e986912b6",
        when="@2.72",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v4.44.0",
        commit="3a024a54bb086a16d7ccbb5ff854d8be4b3c3a27",
        when="@2.71",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v4.40.0",
        commit="bfea7ae9482f508f66f7964cf98908c7a6c63ce8",
        when="@2.70",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v4.37.0",
        commit="267dc7326176c27d90cb40a6dab0419655a385ad",
        when="@2.69",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v4.36.0",
        commit="55e58a5319e00ca30fc4f18a91757227e0389e6b",
        when="@2.68",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.72.0",
        commit="e01a441a7528f70584bb0f4ab6df35bee75d9c74",
        when="@2.66:2.67",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.68.0",
        commit="ac3533a11ea5a75afdbaf8b2bb2f69e51bd99edc",
        when="@2.63:2.65",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.65.0",
        commit="a1e28e6ec25bbbc7397549be73e19fd32cdc2323",
        when="@2.62",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.64.0",
        commit="923f364385f992d66021aac9b9dddadf57a6ec14",
        when="@2.60:2.61",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.62.1",
        commit="e08e8804bcf081bd690d484e010bb6c865ef547f",
        when="@2.56:2.59",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.58.1",
        commit="16805723f4c7a9449c429e955d74f4f2f7ee41a4",
        when="@2.55",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.55.0",
        commit="ee49277f13b9b223cd86129a0c7094a359cbc4db",
        when="@2.51:2.54",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.51.0",
        commit="53fae1237c88f9a6e60393dc6e4781555786b659",
        when="@2.48:2.50",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.46.0",
        commit="00bfd6ce4d7d8152433b2b1ad2cbb6d6f6c7066a",
        when="@2.47",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.45.2",
        commit="0f40e433189902d30af15fc92ace18dbf950d273",
        when="@2.45:2.46",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.40.0",
        commit="92e9910b1f70d6ea75e9f552fd672001b740b15b",
        when="@2.44",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.36.0",
        commit="e69296a5955ccc08618673125fccda0d0ca979ea",
        when="@2.42.0:2.43",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.31.0",
        commit="7dc4c819dc5169e6b887374aa0fa0a8f71846832",
        when="@2.40.0:2.41",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.28.0",
        commit="cb919eaea9489a2852d830a1eebf45b3c6acd223",
        when="@2.36.0:2.39",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.24.0",
        commit="5664d95fddff4afd01a2d7388a8bd99123d65e7d",
        when="@2.34.0:2.35",
        placement="ESMA_cmake",
    )
    resource(
        name="esma_cmake",
        git="https://github.com/GEOS-ESM/ESMA_cmake.git",
        tag="v3.21.0",
        commit="6df72eb873659eb55bc119f320a6e6e7bd23f5b1",
        when="@2.22.0:2.33",
        placement="ESMA_cmake",
    )

    # MAPL only compiles with MPICH from version 2.42.0 and higher so we conflict
    # with older versions. Also, it's only been tested with MPICH 4, so we don't
    # allow older MPICH
    conflicts("mpich@:3")
    conflicts("mpich@4", when="@:2.41")

    # MAPL only supports gcc 13 from MAPL 2.45 onwards, so we only allow
    # builds with gcc 13 from that version onwards
    conflicts("%gcc@13:", when="@:2.44")

    # MAPL can use ifx only from MAPL 2.51 onwards and only supports
    # ifx 2025.0 and newer due to bugs in ifx.
    conflicts("^[virtuals=fortran] intel-oneapi-compilers@2025:", when="@:2.50")

    # Flang is only supported from MAPL 2.67 onwards,
    # and only flang 22.1.0 and newer due to bugs in flang.
    conflicts("^[virtuals=fortran] llvm@22.1.0:", when="@:2.66")
    conflicts("^[virtuals=fortran] llvm@:21")

    variant("flap", default=False, description="Build with FLAP support", when="@:2.39")
    variant("pflogger", default=True, description="Build with pFlogger support")
    variant("fargparse", default=True, description="Build with fArgParse support")
    variant("shared", default=True, description="Build as shared library")
    variant("debug", default=False, description="Make a debuggable version of the library")
    variant("extdata2g", default=True, description="Use ExtData2G")
    variant("pfunit", default=False, description="Build with pFUnit support")
    variant("f2py", default=False, description="Build with f2py support")
    variant("zstd", default=True, description="Build with ZSTD support", when="@2.49:")

    variant(
        "build_type",
        default="Release",
        description="The build type to build",
        values=("Debug", "Release", "Aggressive"),
    )

    # https://github.com/JCSDA/spack-stack/issues/769
    conflicts("+pflogger", when="@:2.40.3 %intel@2021.7:")
    conflicts("+extdata2g", when="@:2.40.3 %intel@2021.7:")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")

    depends_on("cmake@3.24:", type="build", when="@2.51:")
    depends_on("cmake@3.23:", type="build", when="@2.50")
    depends_on("cmake@3.17:", type="build", when="@:2.49")
    depends_on("mpi")
    depends_on("hdf5 +fortran +hl +mpi")
    depends_on("netcdf-c")
    depends_on("netcdf-c +zstd", when="+zstd")
    depends_on("netcdf-fortran")

    # ESMF dependency
    depends_on("esmf@8.6.1:", when="@2.45:")
    depends_on("esmf@8.6.1:", when="@=2.40.3.1")
    depends_on("esmf@8.6.0", when="@2.44")
    depends_on("esmf@8.5:", when="@2.40:2.43")
    depends_on("esmf@8.4", when="@2.34:2.39")
    depends_on("esmf@8.3", when="@2.22:2.33")
    depends_on("esmf~debug", when="~debug")
    depends_on("esmf+debug", when="+debug")

    # MAPL2 only supports ESMF 9 from 2.61 onwards
    conflicts("esmf@9:", when="@:2.60")

    # udunits dependency from MAPL 2.48 onwards
    depends_on("udunits", when="@2.48:")

    # gFTL dependency
    depends_on("gftl@1.17.0:", when="@2.68:")
    depends_on("gftl@1.16.0:", when="@2.63:2.67")
    depends_on("gftl@1.15.2:", when="@2.55:2.62")
    depends_on("gftl@1.14.0:", when="@2.48:2.54")
    depends_on("gftl@1.13.0:", when="@2.45:2.47")
    depends_on("gftl@1.11.0:", when="@2.44")
    depends_on("gftl@1.10.0:", when="@2.40:2.43")
    depends_on("gftl@1.5.5:1.9", when="@:2.39")

    # gFTL-Shared dependency
    depends_on("gftl-shared@1.12.0:", when="@2.68:")
    depends_on("gftl-shared@1.11.0:", when="@2.63:2.67")
    depends_on("gftl-shared@1.10.0:", when="@2.55:2.62")
    depends_on("gftl-shared@1.9.0:", when="@2.48:2.54")
    depends_on("gftl-shared@1.8.0:", when="@2.45:2.47")
    depends_on("gftl-shared@1.7.0:", when="@2.44")
    depends_on("gftl-shared@1.6.1:", when="@2.40:2.43")
    depends_on("gftl-shared@1.3.1:1.6.0", when="@:2.39")

    # yafyaml dependency
    # Note that MAPL 2.40+ no longer directly requires yafyaml as
    # extdata2g gets yaml support via esmf 8.5.0, but pflogger will
    # bring in yafyaml as a dependency.
    depends_on("yafyaml@1.0.4:", when="@2.23:2.39+extdata2g")
    depends_on("yafyaml@1.0-beta5", when="@:2.22+extdata2g")

    # pflogger dependency
    depends_on("pflogger@1.18.0: +mpi", when="@2.68:+pflogger")
    depends_on("pflogger@1.17.0: +mpi", when="@2.63:2.67+pflogger")
    depends_on("pflogger@1.16.1: +mpi", when="@2.55:2.62+pflogger")
    depends_on("pflogger@1.15.0: +mpi", when="@2.48:2.54+pflogger")
    depends_on("pflogger@1.14.0: +mpi", when="@2.45:2.47+pflogger")
    depends_on("pflogger@1.11.0: +mpi", when="@2.44+pflogger")
    depends_on("pflogger@1.9.5: +mpi", when="@2.40:2.43+pflogger")
    depends_on("pflogger@1.9.1: +mpi", when="@2.23:2.39+pflogger")
    depends_on("pflogger@:1.6 +mpi", when="@:2.22+pflogger")

    # fargparse dependency
    depends_on("fargparse@1.10.0:", when="@2.63:+fargparse")
    depends_on("fargparse@1.9.0:", when="@2.55:2.62+fargparse")
    depends_on("fargparse@1.8.0:", when="@2.48:2.54+fargparse")
    depends_on("fargparse@1.7.0:", when="@2.45:2.47+fargparse")
    depends_on("fargparse@1.6.0:", when="@2.44+fargparse")
    depends_on("fargparse@1.5.0:", when="@2.40:43+fargparse")
    depends_on("fargparse@1.4.1:1.4", when="@:2.39+fargparse")

    # pfunit dependency
    depends_on("pfunit@4.16.0: +mpi +fhamcrest", when="@2.68:+pfunit")
    depends_on("pfunit@4.13.0: +mpi +fhamcrest", when="@2.63:2.67+pfunit")
    depends_on("pfunit@4.11.1: +mpi +fhamcrest", when="@2.55:2.62+pfunit")
    depends_on("pfunit@4.10: +mpi +fhamcrest", when="@2.48:2.54+pfunit")
    depends_on("pfunit@4.9: +mpi +fhamcrest", when="@2.45:2.47+pfunit")
    depends_on("pfunit@4.8: +mpi +fhamcrest", when="@2.44+pfunit")
    depends_on("pfunit@4.7.3: +mpi +fhamcrest", when="@2.40:+pfunit")
    depends_on("pfunit@4.6.1: +mpi +fhamcrest", when="@2.32:+pfunit")
    depends_on("pfunit@4.4.1: +mpi +fhamcrest", when="@2.26:+pfunit")
    depends_on("pfunit@4.2: +mpi +fhamcrest", when="@:2.25+pfunit")

    depends_on("flap", when="+flap")

    depends_on("ecbuild", type="build")

    depends_on("python@3:")
    depends_on("py-numpy", when="+f2py")
    depends_on("perl")

    # when using apple-clang version 15.x or newer, need to use the llvm-openmp library
    depends_on("llvm-openmp", when="%apple-clang@15:", type=("build", "run"))

    # https://community.intel.com/t5/Intel-Fortran-Compiler/Regression-with-fpp-2025-2-0/td-p/1703735
    depends_on("gcc", when="^intel-oneapi-compilers@2025.2", type="build")

    def cmake_args(self):
        args = [
            self.define_from_variant("BUILD_WITH_PFLOGGER", "pflogger"),
            self.define_from_variant("BUILD_WITH_FARGPARSE", "fargparse"),
            self.define_from_variant("BUILD_SHARED_MAPL", "shared"),
            self.define_from_variant("USE_EXTDATA2G", "extdata2g"),
            self.define_from_variant("USE_F2PY", "f2py"),
        ]

        # We only want to add BUILD_WITH_FLAP if we are @:2.39 otherwise
        # there is a weird empty string that gets added to the CMake command
        if self.spec.satisfies("@:2.39"):
            args.append(self.define("BUILD_WITH_FLAP", self.spec.satisfies("+flap")))

        args.append(self.define("CMAKE_MODULE_PATH", self.spec["esmf"].prefix.cmake))

        # Compatibility flags for gfortran
        fflags = []
        if self["fortran"].name == "gcc":
            fflags.append("-ffree-line-length-none")

            gfortran_major_ver = int(self.spec["fortran"].version[0])
            if gfortran_major_ver >= 10:
                fflags.append("-fallow-invalid-boz")
                fflags.append("-fallow-argument-mismatch")

        # https://community.intel.com/t5/Intel-Fortran-Compiler/Regression-with-fpp-2025-2-0/td-p/1703735
        # this is taken care of inside of ESMA_cmake for MAPL 2.62+
        if self.spec.satisfies("@:2.61 ^intel-oneapi-compilers@2025.2"):
            fflags.append(f"-fpp-name={join_path(self.stage.source_path, 'cpp_wrapper.sh')}")

        if fflags:
            args.append(self.define("CMAKE_Fortran_FLAGS", " ".join(fflags)))

        # Scripts often need to know the MPI stack used to setup the environment.
        # Normally, we can autodetect this, but building with Spack does not
        # seem to work. We need to pass in the MPI stack used to CMake
        # via -DMPI_STACK on the CMake command line. We use the following
        # names for the MPI stacks:
        #
        # - MPICH --> mpich
        # - Open MPI --> openmpi
        # - Intel MPI --> intelmpi
        # - MVAPICH --> mvapich
        # - HPE MPT --> mpt
        # - Cray MPICH --> mpich
        # - HPC-X --> openmpi

        if self.spec.satisfies("^mpich"):
            args.append(self.define("MPI_STACK", "mpich"))
        elif self.spec.satisfies("^mvapich2"):
            args.append(self.define("MPI_STACK", "mvapich"))
        elif self.spec.satisfies("^openmpi"):
            args.append(self.define("MPI_STACK", "openmpi"))
        elif self.spec.satisfies("^intel-oneapi-mpi"):
            args.append(self.define("MPI_STACK", "intelmpi"))
        elif self.spec.satisfies("^mvapich"):
            args.append(self.define("MPI_STACK", "mvapich"))
        elif self.spec.satisfies("^mpt"):
            args.append(self.define("MPI_STACK", "mpt"))
        elif self.spec.satisfies("^cray-mpich"):
            args.append(self.define("MPI_STACK", "mpich"))
        elif self.spec.satisfies("^hpcx-mpi"):
            args.append(self.define("MPI_STACK", "openmpi"))
        else:
            raise InstallError("Unsupported MPI stack")

        return args

    def patch(self):
        if "~shared" in self.spec["netcdf-c"]:
            nc_pc_cmd = ["nc-config", "--static", "--libs"]
            nc_flags = subprocess.check_output(nc_pc_cmd, encoding="utf8").strip()
            filter_file(
                "(target_link_libraries[^)]+PUBLIC )", rf"\1 {nc_flags} ", "pfio/CMakeLists.txt"
            )

        # https://community.intel.com/t5/Intel-Fortran-Compiler/Regression-with-fpp-2025-2-0/td-p/1703735
        if self.spec.satisfies("@:2.61 ^intel-oneapi-compilers@2025.2"):
            cpp_wrapper = """#!/usr/bin/env bash
cpp -P -traditional-cpp -undef \"$@\"
"""
            with open(join_path(self.stage.source_path, "cpp_wrapper.sh"), "w") as f:
                f.write(cpp_wrapper)
            set_executable(join_path(self.stage.source_path, "cpp_wrapper.sh"))

            filter_file(
                "SYSTEM_DSO_EXTENSION = SYSTEM_DSO_SUFFIX",
                "SYSTEM_DSO_EXTENSION = 'SYSTEM_DSO_SUFFIX'",
                "shared/DSO_Utilities.F90",
                string=True,
            )

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # esma_cmake, an internal dependency of mapl, is
        # looking for the cmake argument -DBASEDIR, and
        # if it doesn't find it, it's looking for an
        # environment variable with the same name. This
        # name is common and used all over the place,
        # and if it is set it breaks the mapl build.
        env.unset("BASEDIR")

    # We can run some tests to make sure the build is working
    # but we can only do it if the pfunit variant is enabled
    @on_package_attributes(run_tests=True)
    def check(self):
        if not self.spec.satisfies("+pfunit"):
            return
        with working_dir(self.build_directory):
            # The test suite contains a lot of tests. We select only those
            # that are cheap. Note this requires MPI and 6 processes
            ctest("--output-on-failure", "-L", "ESSENTIAL")
