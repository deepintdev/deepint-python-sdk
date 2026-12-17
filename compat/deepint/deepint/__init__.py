#!usr/bin/python

# Copyright 2023 Deep Intelligence
# See LICENSE for details.

"""Previous name of the AIR-Core SDK for Python, kept so that existing code keeps working.

This module re-exports :mod:`aircore`: every class, function and submodule is the same object
(``deepint.core.Model is aircore.core.Model``). New code should use ``import aircore``.
"""

import sys
import warnings

import aircore
from aircore import *  # noqa: F401,F403
from aircore import USER_AGENT, __version__  # noqa: F401

warnings.warn('The deepint module is now called aircore: use "import aircore" instead of "import deepint". '
              'The old name keeps working as an alias.', DeprecationWarning, stacklevel=2)

# make the submodules importable under the old name too (deepint.core, deepint.auth.credentials, ...)
for _name, _module in list(sys.modules.items()):
    if _name.startswith('aircore.') and _module is not None:
        sys.modules.setdefault('deepint' + _name[len('aircore'):], _module)
        if _name.count('.') == 1:
            globals().setdefault(_name.split('.', 1)[1], _module)

del _name, _module, sys, warnings
