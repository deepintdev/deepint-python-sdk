#!usr/bin/python

# Copyright 2023 Deep Intelligence
# See LICENSE for details.

# Distribution under the previous name of the AIR-Core SDK for Python. It installs aircore-sdk and keeps
# `import deepint` working (deepint/__init__.py is the same alias that aircore-sdk ships), so that
# `pip install -U deepint` moves existing projects to the new package without breaking them.

import io

from setuptools import setup

VERSION = '2.1.0'  # keep equal to aircore/_version.py

with io.open('README.md', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='deepint',
    version=VERSION,
    packages=['deepint'],
    install_requires=[f'aircore-sdk=={VERSION}'],
    url='https://air-core.io/',
    license='Copyright',
    author='AIR Institute',
    description='Previous name of aircore-sdk, the Python SDK for AIR-Core: installs aircore-sdk.',
    long_description=long_description,
    long_description_content_type='text/markdown',
    python_requires='>=3.8',
    classifiers=[
        "Development Status :: 7 - Inactive",
        "Programming Language :: Python :: 3 :: Only",
    ],
    project_urls={
        'Homepage': 'https://app.air-core.io',
        'Source': 'https://github.com/deepintdev/deepint-python-sdk',
    },
)
