# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import pathlib
import platform
import re
import shutil

import pytest
from spack_repo.builtin.build_systems import autotools, cmake

import spack.platforms.test
from spack.build_environment import setup_package
from spack.concretize import concretize_one
from spack.environment import Environment
from spack.installer import PackageInstaller
from spack.package import (
    FileList,
    InstallError,
    MakeExecutable,
    create_builder,
    find,
    which,
    working_dir,
)

DATA_PATH = pathlib.Path(__file__).parent / "data"


def build_log_contents(exc_info) -> str:
    """Return the concatenated build logs referenced by an ``InstallError``."""
    contents = []
    # The first line is a header, every line after it is "<spec>: <log path>".
    for line in str(exc_info.value).splitlines()[1:]:
        _, _, log_path = line.rpartition(": ")
        with open(log_path.strip(), encoding="utf-8") as f:
            contents.append(f.read())
    return "\n".join(contents)


@pytest.fixture
def concretize_and_setup(default_mock_concretization, monkeypatch):
    def _func(spec_str):
        s = default_mock_concretization(spec_str)
        setup_package(s.package, False)
        monkeypatch.setattr(s.package.module, "make", MakeExecutable("make", jobs=1))
        monkeypatch.setattr(s.package.module, "ninja", MakeExecutable("ninja", jobs=1))
        return s

    return _func


@pytest.fixture
def test_dir(tmp_path: pathlib.Path):
    def _func(dir_str):
        shutil.copytree(dir_str, tmp_path / "test")
        return str(tmp_path / "test")

    return _func


@pytest.mark.not_on_windows("make not available on Windows")
@pytest.mark.usefixtures("config", "mock_packages", "working_env")
class TestTargets:
    @pytest.mark.parametrize("input_dir", DATA_PATH.glob("make/affirmative/*"))
    def test_affirmative_make_check(self, input_dir, test_dir, concretize_and_setup):
        """Tests that Spack correctly detects targets in a Makefile."""
        s = concretize_and_setup("mpich")
        with working_dir(test_dir(input_dir)):
            assert s.package._has_make_target("check")
            s.package._if_make_target_execute("check")

    @pytest.mark.parametrize("input_dir", DATA_PATH.glob("make/negative/*"))
    @pytest.mark.regression("9067")
    def test_negative_make_check(self, input_dir, test_dir, concretize_and_setup):
        """Tests that Spack correctly ignores false positives in a Makefile."""
        s = concretize_and_setup("mpich")
        with working_dir(test_dir(input_dir)):
            assert not s.package._has_make_target("check")
            s.package._if_make_target_execute("check")

    @pytest.mark.skipif(not which("ninja"), reason="ninja is not installed")
    @pytest.mark.parametrize("input_dir", DATA_PATH.glob("ninja/affirmative/*"))
    def test_affirmative_ninja_check(self, input_dir, test_dir, concretize_and_setup):
        """Tests that Spack correctly detects targets in a Ninja build script."""
        s = concretize_and_setup("mpich")
        with working_dir(test_dir(input_dir)):
            assert s.package._has_ninja_target("check")
            s.package._if_ninja_target_execute("check")

    @pytest.mark.skipif(not which("ninja"), reason="ninja is not installed")
    @pytest.mark.parametrize("input_dir", DATA_PATH.glob("ninja/negative/*"))
    def test_negative_ninja_check(self, input_dir, test_dir, concretize_and_setup):
        """Tests that Spack correctly ignores false positives in a Ninja
        build script.
        """
        s = concretize_and_setup("mpich")
        with working_dir(test_dir(input_dir)):
            assert not s.package._has_ninja_target("check")
            s.package._if_ninja_target_execute("check")


@pytest.mark.not_on_windows("autotools not available on windows")
@pytest.mark.usefixtures("mock_packages")
class TestAutotoolsPackage:
    def test_with_or_without(self, default_mock_concretization):
        s = default_mock_concretization("pkg-a")
        options = s.package.with_or_without("foo")

        # Ensure that values that are not representing a feature
        # are not used by with_or_without
        assert "--without-none" not in options
        assert "--with-bar" in options
        assert "--without-baz" in options
        assert "--no-fee" in options

        def activate(value):
            return "something"

        options = s.package.with_or_without("foo", activation_value=activate)
        assert "--without-none" not in options
        assert "--with-bar=something" in options
        assert "--without-baz" in options
        assert "--no-fee" in options

        options = s.package.enable_or_disable("foo")
        assert "--disable-none" not in options
        assert "--enable-bar" in options
        assert "--disable-baz" in options
        assert "--disable-fee" in options

        options = s.package.with_or_without("bvv")
        assert "--with-bvv" in options

        options = s.package.with_or_without("lorem-ipsum", variant="lorem_ipsum")
        assert "--without-lorem-ipsum" in options

    @pytest.mark.parametrize("method", ["with_or_without", "enable_or_disable"])
    @pytest.mark.parametrize("variant", ["autofoo", "autobar"])
    def test_auto_leaves_features_unchanged(self, default_mock_concretization, method, variant):
        s = default_mock_concretization(f"pkg-a {variant}=auto")
        configure_options = getattr(s.package, method)

        assert configure_options(variant) == []
        assert configure_options("renamed-feature", variant=variant) == []

        def activate(value):
            pytest.fail("auto must not evaluate activation values")

        assert configure_options(variant, activation_value=activate) == []

    @pytest.mark.parametrize(
        "method,enable,disable",
        [("with_or_without", "with", "without"), ("enable_or_disable", "enable", "disable")],
    )
    @pytest.mark.parametrize("value", ["bar", "bar,baz"])
    def test_auto_explicit_features(
        self, default_mock_concretization, method, enable, disable, value
    ):
        s = default_mock_concretization(f"pkg-a autofoo={value}")
        options = getattr(s.package, method)("autofoo", activation_value=lambda value: "selected")
        assert options == [
            f"--{enable}-bar=selected",
            f"--{enable}-baz=selected" if value == "bar,baz" else f"--{disable}-baz",
        ]

    def test_none_is_allowed(self, default_mock_concretization):
        s = default_mock_concretization("pkg-a foo=none")
        options = s.package.with_or_without("foo")

        # Ensure that values that are not representing a feature
        # are not used by with_or_without
        assert "--with-none" not in options
        assert "--without-bar" in options
        assert "--without-baz" in options
        assert "--no-fee" in options

    def test_libtool_archive_files_are_deleted_by_default(self, mutable_database):
        # Install a package that creates a mock libtool archive
        s = concretize_one("libtool-deletion")
        PackageInstaller([s.package], explicit=True).install()

        # Assert the libtool archive is not there and we have
        # a log of removed files
        assert not os.path.exists(create_builder(s.package).libtool_archive_file)
        search_directory = os.path.join(s.prefix, ".spack")
        libtool_deletion_log = find(search_directory, "removed_la_files.txt", recursive=True)
        assert libtool_deletion_log

    def test_libtool_archive_files_might_be_installed_on_demand(
        self, mutable_database, monkeypatch
    ):
        # Install a package that creates a mock libtool archive,
        # patch its package to preserve the installation
        s = concretize_one("libtool-deletion")
        monkeypatch.setattr(type(create_builder(s.package)), "install_libtool_archives", True)
        PackageInstaller([s.package], explicit=True).install()

        # Assert libtool archives are installed
        assert os.path.exists(create_builder(s.package).libtool_archive_file)

    def test_autotools_gnuconfig_replacement(self, mutable_database):
        """
        Tests whether only broken config.sub and config.guess are replaced with
        files from working alternatives from the gnuconfig package.
        """
        s = concretize_one("autotools-config-replacement +patch_config_files +gnuconfig")
        PackageInstaller([s.package]).install()

        with open(os.path.join(s.prefix.broken, "config.sub"), encoding="utf-8") as f:
            assert "gnuconfig version of config.sub" in f.read()

        with open(os.path.join(s.prefix.broken, "config.guess"), encoding="utf-8") as f:
            assert "gnuconfig version of config.guess" in f.read()

        with open(os.path.join(s.prefix.working, "config.sub"), encoding="utf-8") as f:
            assert "gnuconfig version of config.sub" not in f.read()

        with open(os.path.join(s.prefix.working, "config.guess"), encoding="utf-8") as f:
            assert "gnuconfig version of config.guess" not in f.read()

    def test_autotools_gnuconfig_replacement_disabled(self, mutable_database):
        """
        Tests whether disabling patch_config_files
        """
        s = concretize_one("autotools-config-replacement ~patch_config_files +gnuconfig")
        PackageInstaller([s.package]).install()

        with open(os.path.join(s.prefix.broken, "config.sub"), encoding="utf-8") as f:
            assert "gnuconfig version of config.sub" not in f.read()

        with open(os.path.join(s.prefix.broken, "config.guess"), encoding="utf-8") as f:
            assert "gnuconfig version of config.guess" not in f.read()

        with open(os.path.join(s.prefix.working, "config.sub"), encoding="utf-8") as f:
            assert "gnuconfig version of config.sub" not in f.read()

        with open(os.path.join(s.prefix.working, "config.guess"), encoding="utf-8") as f:
            assert "gnuconfig version of config.guess" not in f.read()

    @pytest.mark.disable_clean_stage_check
    @pytest.mark.skipif(
        platform.machine() not in ("AMD64", "x86_64"), reason="test data is specific for x86_64"
    )
    def test_autotools_gnuconfig_replacement_no_gnuconfig(self, mutable_database, monkeypatch):
        """
        Tests whether a useful error message is shown when patch_config_files is
        enabled, but gnuconfig is not listed as a direct build dependency.
        """
        monkeypatch.setattr(spack.platforms.test.Test, "default", "x86_64")
        s = concretize_one("autotools-config-replacement +patch_config_files ~gnuconfig")

        with pytest.raises(InstallError) as exc_info:
            PackageInstaller([s.package]).install()

        msg = "Cannot patch config files: missing dependencies: gnuconfig"
        assert re.search(msg, build_log_contents(exc_info))

    @pytest.mark.disable_clean_stage_check
    def test_broken_external_gnuconfig(self, mutable_database, tmp_path: pathlib.Path):
        """
        Tests whether we get a useful error message when gnuconfig is marked
        external, but the install prefix is misconfigured and no config.guess
        and config.sub substitute files are found in the provided prefix.
        """
        (tmp_path / "env" / "gnuconfig").mkdir(parents=True)
        (tmp_path / "env" / "spack.yaml").write_text(
            f"""\
spack:
  specs:
  - 'autotools-config-replacement +patch_config_files +gnuconfig'
  packages:
    gnuconfig:
      buildable: false
      externals:
      - spec: gnuconfig@1.0.0
        prefix: {tmp_path / "env" / "gnuconfig"}
""",
            encoding="utf-8",
        )

        with Environment(str(tmp_path / "env")) as e:
            e.concretize()
            with pytest.raises(InstallError) as exc_info:
                e.install_all()

        msg = "Spack could not find `config.guess`.*misconfigured as an external package"
        assert re.search(msg, build_log_contents(exc_info), re.DOTALL)


@pytest.mark.usefixtures("config", "mock_packages")
class TestCMakePackage:
    def test_cmake_std_args(self, default_mock_concretization):
        # Call the function on a CMakePackage instance
        s = default_mock_concretization("cmake-client")
        expected = cmake.CMakeBuilder.std_args(s.package)
        assert create_builder(s.package).std_cmake_args == expected

        # Call it on another kind of package
        s = default_mock_concretization("mpich")
        assert cmake.CMakeBuilder.std_args(s.package)

    def test_cmake_dependent_args(self, default_mock_concretization):
        # Call the function on a CMakePackage instance
        s = default_mock_concretization("cmake-client +cmake_hints")
        args = cmake.CMakeBuilder.std_args(s.package)
        assert '-DCMAKE_HINTS_ARG:STRING="Foo"' in args

    def test_cmake_bad_generator(self, default_mock_concretization):
        s = default_mock_concretization("cmake-client")
        with pytest.raises(InstallError):
            cmake.CMakeBuilder.std_args(s.package, generator="Yellow Sticky Notes")

    def test_cmake_secondary_generator(self, default_mock_concretization):
        s = default_mock_concretization("cmake-client")
        assert cmake.CMakeBuilder.std_args(s.package, generator="CodeBlocks - Unix Makefiles")

    def test_define(self, default_mock_concretization):
        s = default_mock_concretization("cmake-client")

        define = s.package.define
        for cls in (list, tuple):
            assert define("MULTI", cls(["right", "up"])) == "-DMULTI:STRING=right;up"

        file_list = FileList(["/foo", "/bar"])
        assert define("MULTI", file_list) == "-DMULTI:STRING=/foo;/bar"

        assert define("ENABLE_TRUTH", False) == "-DENABLE_TRUTH:BOOL=OFF"
        assert define("ENABLE_TRUTH", True) == "-DENABLE_TRUTH:BOOL=ON"

        assert define("SINGLE", "red") == "-DSINGLE:STRING=red"

    def test_define_rejects_name_with_type_or_value(self, default_mock_concretization):
        s = default_mock_concretization("cmake-client")

        define = s.package.define

        # including either ':' or '=' in the name silently corrupts the variable name or
        # corrupts its value
        for bad_name in ("ENABLE_TRUTH:BOOL", "ENABLE_TRUTH:BOOL=ON", "ENABLE_TRUTH=ON", ""):
            with pytest.raises(ValueError, match="CMake variable name"):
                define(bad_name, True)

    def test_define_from_variant(self):
        s = concretize_one("cmake-client multi=up,right ~truthy single=red")

        arg = s.package.define_from_variant("MULTI")
        assert arg == "-DMULTI:STRING=right;up"

        arg = s.package.define_from_variant("ENABLE_TRUTH", "truthy")
        assert arg == "-DENABLE_TRUTH:BOOL=OFF"

        arg = s.package.define_from_variant("SINGLE")
        assert arg == "-DSINGLE:STRING=red"

        with pytest.raises(KeyError, match="not a variant"):
            s.package.define_from_variant("NONEXISTENT")

    def test_cmake_std_args_cuda(self, default_mock_concretization):
        s = default_mock_concretization("vtk-m +cuda cuda_arch=70 ^cmake@3.23")
        option = cmake.CMakeBuilder.define_cuda_architectures(s.package)
        assert "-DCMAKE_CUDA_ARCHITECTURES:STRING=70" == option

    def test_cmake_std_args_hip(self, default_mock_concretization):
        s = default_mock_concretization("vtk-m +rocm amdgpu_target=gfx900 ^cmake@3.23")
        option = cmake.CMakeBuilder.define_hip_architectures(s.package)
        assert "-DCMAKE_HIP_ARCHITECTURES:STRING=gfx900" == option


@pytest.mark.usefixtures("config", "mock_packages")
class TestDownloadMixins:
    """Test GnuMirrorPackage, SourceforgePackage, SourcewarePackage and XorgPackage."""

    @pytest.mark.parametrize(
        "spec_str,expected_url",
        [
            # GnuMirrorPackage
            ("mirror-gnu", "https://ftpmirror.gnu.org/make/make-4.2.1.tar.gz"),
            # SourceforgePackage
            ("mirror-sourceforge", "https://prdownloads.sourceforge.net/tcl/tcl8.6.5-src.tar.gz"),
            # SourcewarePackage
            ("mirror-sourceware", "https://sourceware.org/pub/bzip2/bzip2-1.0.8.tar.gz"),
            # XorgPackage
            (
                "mirror-xorg",
                "https://www.x.org/archive/individual/util/util-macros-1.19.1.tar.bz2",
            ),
        ],
    )
    def test_attributes_defined(self, default_mock_concretization, spec_str, expected_url):
        s = default_mock_concretization(spec_str)
        assert s.package.urls[0] == expected_url

    @pytest.mark.parametrize(
        "spec_str,error_fmt",
        [
            # GnuMirrorPackage
            ("mirror-gnu-broken", r"{0} must define a `gnu_mirror_path` attribute"),
            # SourceforgePackage
            (
                "mirror-sourceforge-broken",
                r"{0} must define a `sourceforge_mirror_path` attribute",
            ),
            # SourcewarePackage
            ("mirror-sourceware-broken", r"{0} must define a `sourceware_mirror_path` attribute"),
            # XorgPackage
            ("mirror-xorg-broken", r"{0} must define a `xorg_mirror_path` attribute"),
        ],
    )
    def test_attributes_missing(self, default_mock_concretization, spec_str, error_fmt):
        s = default_mock_concretization(spec_str)
        error_msg = error_fmt.format(type(s.package).__name__)
        with pytest.raises(AttributeError, match=error_msg):
            s.package.urls


def test_cmake_define_from_variant_conditional(default_mock_concretization):
    """Test that define_from_variant returns empty string when a condition on a variant
    is not met. When this is the case, the variant is not set in the spec."""
    s = default_mock_concretization("cmake-conditional-variants-test")
    assert "example" not in s.variants
    assert s.package.define_from_variant("EXAMPLE", "example") == ""


def test_autotools_args_from_conditional_variant(default_mock_concretization):
    """Test that _activate_or_not returns an empty string when a condition on a variant
    is not met. When this is the case, the variant is not set in the spec."""
    s = default_mock_concretization("autotools-conditional-variants-test")
    assert "example" not in s.variants
    assert len(create_builder(s.package)._activate_or_not("example", "enable", "disable")) == 0


def test_autoreconf_search_path_args_multiple(default_mock_concretization, tmp_path: pathlib.Path):
    """autoreconf should receive the right -I flags with search paths for m4 files
    for build deps."""
    spec = default_mock_concretization("dttop")
    aclocal_fst = tmp_path / "fst" / "share" / "aclocal"
    aclocal_snd = tmp_path / "snd" / "share" / "aclocal"
    aclocal_fst.mkdir(parents=True)
    aclocal_snd.mkdir(parents=True)
    build_dep_one, build_dep_two = spec.dependencies(deptype="build")
    build_dep_one.set_prefix(str(tmp_path / "fst"))
    build_dep_two.set_prefix(str(tmp_path / "snd"))
    assert autotools._autoreconf_search_path_args(spec) == [
        "-I",
        str(aclocal_fst),
        "-I",
        str(aclocal_snd),
    ]


def test_autoreconf_search_path_args_skip_automake(
    default_mock_concretization, tmp_path: pathlib.Path
):
    """automake's aclocal dir should not be added as -I flag as it is a default
    3rd party dir search path, and if it's a system version it usually includes
    m4 files shadowing spack deps."""
    spec = default_mock_concretization("dttop")
    (tmp_path / "fst" / "share" / "aclocal").mkdir(parents=True)
    aclocal_snd = tmp_path / "snd" / "share" / "aclocal"
    aclocal_snd.mkdir(parents=True)
    build_dep_one, build_dep_two = spec.dependencies(deptype="build")
    build_dep_one.name = "automake"
    build_dep_one.set_prefix(str(tmp_path / "fst"))
    build_dep_two.set_prefix(str(tmp_path / "snd"))
    assert autotools._autoreconf_search_path_args(spec) == ["-I", str(aclocal_snd)]


def test_autoreconf_search_path_args_external_order(
    default_mock_concretization, tmp_path: pathlib.Path
):
    """When a build dep is external, its -I flag should occur last"""
    spec = default_mock_concretization("dttop")
    aclocal_fst = tmp_path / "fst" / "share" / "aclocal"
    aclocal_snd = tmp_path / "snd" / "share" / "aclocal"
    aclocal_fst.mkdir(parents=True)
    aclocal_snd.mkdir(parents=True)
    build_dep_one, build_dep_two = spec.dependencies(deptype="build")
    build_dep_one.external_path = str(tmp_path / "fst")
    build_dep_two.set_prefix(str(tmp_path / "snd"))
    assert autotools._autoreconf_search_path_args(spec) == [
        "-I",
        str(aclocal_snd),
        "-I",
        str(aclocal_fst),
    ]


def test_autoreconf_search_path_skip_nonexisting(
    default_mock_concretization, tmp_path: pathlib.Path
):
    """Skip -I flags for non-existing directories"""
    spec = default_mock_concretization("dttop")
    build_dep_one, build_dep_two = spec.dependencies(deptype="build")
    build_dep_one.set_prefix(str(tmp_path / "fst"))
    build_dep_two.set_prefix(str(tmp_path / "snd"))
    assert autotools._autoreconf_search_path_args(spec) == []


def test_autoreconf_search_path_dont_repeat(default_mock_concretization, tmp_path: pathlib.Path):
    """Do not add the same -I flag twice to keep things readable for humans"""
    spec = default_mock_concretization("dttop")
    aclocal = tmp_path / "prefix" / "share" / "aclocal"
    aclocal.mkdir(parents=True)
    build_dep_one, build_dep_two = spec.dependencies(deptype="build")
    build_dep_one.external_path = str(tmp_path / "prefix")
    build_dep_two.external_path = str(tmp_path / "prefix")
    assert autotools._autoreconf_search_path_args(spec) == ["-I", str(aclocal)]
