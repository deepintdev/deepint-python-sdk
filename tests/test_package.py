#!usr/bin/python

# Copyright 2023 Deep Intelligence
# See LICENSE for details.

# Offline tests for the package name: aircore is the package and deepint its previous name, kept as an alias.

import importlib
import os
import sys
import warnings
from unittest import mock

import pytest

import aircore

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def import_alias():
    """Imports deepint from scratch and returns it with the warnings raised by the import."""
    for name in [n for n in sys.modules if n == 'deepint' or n.startswith('deepint.')]:
        del sys.modules[name]
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        module = importlib.import_module('deepint')
    return module, caught


def test_version_and_user_agent():
    assert aircore.__version__ == '2.1.0'
    assert aircore.USER_AGENT == f'aircore-python/{aircore.__version__}'


def test_alias_warns_to_import_aircore():
    _, caught = import_alias()
    deprecations = [w for w in caught if issubclass(w.category, DeprecationWarning)]
    assert deprecations
    assert 'import aircore' in str(deprecations[0].message)


def test_alias_exports_the_same_objects():
    deepint, _ = import_alias()
    for name in ('Organization', 'Workspace', 'Source', 'Model', 'Automation', 'Credentials', 'Task',
                 'DeepintHTTPError', 'CustomEndpointCall', 'set_api_version', 'parse_url'):
        assert getattr(deepint, name) is getattr(aircore, name), name
    assert deepint.__version__ == aircore.__version__
    assert deepint.core is aircore.core


def test_alias_submodules_are_the_same_modules():
    import_alias()
    import deepint.auth.credentials
    import deepint.core.model
    import deepint.util.request
    from deepint.core import Workspace
    from deepint.error import DeepintCredentialsError

    import aircore.auth.credentials
    import aircore.core.model
    import aircore.util.request

    assert deepint.core.model is aircore.core.model
    assert deepint.auth.credentials is aircore.auth.credentials
    assert deepint.util.request is aircore.util.request
    assert Workspace is aircore.Workspace
    assert DeepintCredentialsError is aircore.DeepintCredentialsError


def test_alias_shares_state_and_patches():
    import_alias()
    import deepint
    previous = aircore.get_api_version()
    try:
        deepint.set_api_version('v1')
        assert aircore.get_api_version() == 'v1'
    finally:
        aircore.set_api_version(previous)
    with mock.patch('deepint.util.request.requests.request') as request:
        assert aircore.util.request.requests.request is request


def test_compat_distribution_ships_the_same_alias():
    with open(os.path.join(ROOT, 'deepint', '__init__.py'), encoding='utf-8') as f:
        alias = f.read()
    with open(os.path.join(ROOT, 'compat', 'deepint', 'deepint', '__init__.py'), encoding='utf-8') as f:
        assert f.read() == alias


def test_requests_send_the_user_agent():
    response = mock.Mock(status_code=200)
    response.json.return_value = {}
    with mock.patch('aircore.util.request.requests.request', return_value=response) as request:
        aircore.util.request.handle_request(credentials=aircore.Credentials(token='tkn', instance='app.air-core.io'),
                                            method='GET', path='/api/v1/who')
    headers = request.call_args.kwargs['headers']
    assert headers['User-Agent'] == aircore.USER_AGENT
    assert headers['x-auth-token'] == 'tkn'


if __name__ == '__main__':
    sys.exit(pytest.main([__file__]))
