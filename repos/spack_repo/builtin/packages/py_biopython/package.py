# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBiopython(PythonPackage):
    """A distributed collaborative effort to develop Python libraries and
    applications which address the needs of current and future work in
    bioinformatics.
    """

    homepage = "https://biopython.org/wiki/Main_Page"
    pypi = "biopython/biopython-1.79.tar.gz"

    maintainers("RMeli")

    license("BSD-3-Clause")

    version("1.89", sha256="d1cbe2136e14cab678ae89d4765893dd155a0250dc3bb0b42dda5a3214182820")

    with default_args(deprecated=True):
        version("1.87", sha256="8456c803459b679a9712422e5a7fd9809f2f089bf69bb085f3b077946ac9bdbf")
        version("1.86", sha256="93a50b586a4d2cec68ab2f99d03ef583c5761d8fba5535cb8e81da781d0d92ff")
        version("1.85", sha256="5dafab74059de4e78f49f6b5684eddae6e7ce46f09cfa059c1d1339e8b1ea0a6")
        version("1.84", sha256="60fbe6f996e8a6866a42698c17e552127d99a9aab3259d6249fbaabd0e0cc7b4")
        version("1.83", sha256="78e6bfb78de63034037afd35fe77cb6e0a9e5b62706becf78a7d922b16ed83f7")
        version("1.81", sha256="2cf38112b6d8415ad39d6a611988cd11fb5f33eb09346666a87263beba9614e0")
        version("1.80", sha256="52805e9af88767e450e2df8113b5bc59e964e2e8a7bb803a83570bdbb51c0e43")
        version("1.79", sha256="edb07eac99d3b8abd7ba56ff4bedec9263f76dfc3c3f450e7d2e2bcdecf8559b")
        version("1.78", sha256="1ee0a0b6c2376680fea6642d5080baa419fd73df104a62d58a8baf7a8bbe4564")
        version("1.73", sha256="70c5cc27dc61c23d18bb33b6d38d70edc4b926033aea3b7434737c731c94a5e0")

    # py-angel requires Biopython through 1.72 and py-breakseq2 pins 1.65.
    version("1.70", sha256="4a7c5298f03d1a45523f32bae1fffcff323ea9dce007fb1241af092f5ab2e45b")
    version("1.65", sha256="6d591523ba4d07a505978f6e1d7fac57e335d6d62fb5b0bcb8c40bdde5c8998e")

    depends_on("c", type="build")

    depends_on("python@3.10:", type=("build", "run"), when="@1.86:")
    depends_on("python@3.9:", type=("build", "run"), when="@1.84:")
    depends_on("python@3.8:", type=("build", "run"), when="@1.83:")
    depends_on("python@3.7:", type=("build", "run"), when="@1.80:")
    depends_on("python@3.6:", type=("build", "run"), when="@1.77:")
    depends_on("python@2.7,3.5:3.9", type=("build", "run"), when="@1.75:1.76")
    depends_on("python@2.7,3.4:3.9", type=("build", "run"), when="@1.70:1.74")
    depends_on("python@2.7,3.3:3.9", type=("build", "run"), when="@1.69")
    depends_on("python@2.6:2.7,3.3:3.9", type=("build", "run"), when="@1.63:1.68")

    depends_on("py-numpy", type=("build", "run"))
    # https://github.com/biopython/biopython/issues/4676
    depends_on("py-numpy@:1", when="@:1.83", type=("build", "run"))

    depends_on("py-setuptools@74.1:", type="build", when="@1.87:")
    depends_on("py-setuptools", type="build")
