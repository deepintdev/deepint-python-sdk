#!usr/bin/python

# Copyright 2023 Deep Intelligence
# See LICENSE for details.

import io
import re

from setuptools import find_packages, setup


def readme():
    with io.open('README.md', encoding='utf-8') as f:
        return f.read()


def version():
    with io.open('aircore/_version.py', encoding='utf-8') as f:
        return re.search(r"^__version__ = '([^']+)'", f.read(), re.M).group(1)


def requirements(filename):
    reqs = list()
    with io.open(filename, encoding='utf-8') as f:
        for line in f.readlines():
            line = line.strip()
            if line and not line.startswith('#'):
                reqs.append(line)
    return reqs


setup(
    name='aircore-sdk',
    version=version(),
    # aircore is the package; deepint is the previous name, kept as an alias that re-exports aircore
    packages=find_packages(include=['aircore', 'aircore.*', 'deepint']),
    url='https://air-core.io/',
    download_url='https://github.com/deepintdev/deepint-python-sdk/archive/master.zip',
    license='Copyright',
    author='AIR Institute',
    description='Python SDK for AIR-Core (app.air-core.io): organizations, workspaces, sources, models, '
                'visualizations, dashboards, automations and tasks, with pandas integration.',
    long_description=readme(),
    long_description_content_type='text/markdown',
    install_requires=requirements(filename='requirements.txt'),
    include_package_data=True,
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Programming Language :: Python :: 3 :: Only",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Database :: Database Engines/Servers",
        "Topic :: Scientific/Engineering :: Visualization",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Software Development :: Libraries"
    ],
    python_requires='>=3.8',
    extras_require={
        "tests": requirements(filename='tests/requirements.txt'),
        "docs": requirements(filename='docs/requirements.txt')
    },
    keywords=', '.join([
        'aircore', 'AIR-Core', 'sdk', 'api', 'machine learning', 'datawarehouse', 'analysis',
        'big data', 'IoT', 'Industry 4.0', 'Healthcare', 'smart cities'
    ]),
    project_urls={
        'Homepage': 'https://app.air-core.io',
        'Bug Reports': 'https://github.com/deepintdev/deepint-python-sdk/issues',
        'Source': 'https://github.com/deepintdev/deepint-python-sdk',
        'Documentation': 'https://deepint-python-sdk.readthedocs.io/en/latest/index.html'
    },
)
