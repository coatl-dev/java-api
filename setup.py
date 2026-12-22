# pylint: skip-file
"""Java API Specification"""

import tarfile
from setuptools import setup

# Python 2.7 defaults to GNU tar headers, but PyPI requires pax format for
# source distributions.
tarfile.DEFAULT_FORMAT = tarfile.PAX_FORMAT
tarfile.TarFile.format = tarfile.PAX_FORMAT

setup()
