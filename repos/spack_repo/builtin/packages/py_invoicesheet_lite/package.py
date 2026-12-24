# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyInvoicesheetLite(PythonPackage):
    """InvoiceSheet Lite: convert up to 10 invoice PDFs to an Excel
    workbook locally (free lite tier)."""

    homepage = "https://github.com/bailey3039/invoicesheet"
    pypi = "invoicesheet-lite/invoicesheet_lite-0.1.0.tar.gz"

    maintainers("bailey3039")

    license("MIT")

    version(
        "0.1.0",
        sha256="ff837c9fea67d1a10d00f81ca8bcc6fce074a8822e4a3f28d4bb0ab1ddf29e15",
    )

    depends_on("python@3.9:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
    depends_on("py-pypdf", type=("build", "run"))
    depends_on("py-openpyxl", type=("build", "run"))
