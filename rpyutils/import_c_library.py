# Copyright 2020 Amazon.com Inc or its affiliates. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import importlib.util
import os
import sys
import sysconfig
from types import ModuleType
from typing import Optional

from rpyutils import add_dll_directories_from_env


def import_c_library(name: str, package: Optional[str] = None) -> ModuleType:
    """
    Import and return a C extension library using importlib, with consistent error messaging.

    See importlib.import_module documentation for details on the parameters and return type.

    :param name
    :param package
    :return The loaded module
    :raises ImportError
    """
    try:
        # Since Python 3.8, on Windows we should ensure DLL directories are
        # explicitly added to the search path.
        # See https://docs.python.org/3/whatsnew/3.8.html#bpo-36085-whatsnew
        with add_dll_directories_from_env('PATH'):
            return importlib.import_module(name, package=package)
    except ImportError as e:
        distro = os.environ.get('ROS_DISTRO', 'rolling')
        page = f'https://docs.ros.org/en/{distro}/Get-Started/Installation/Installation-Troubleshooting.html'  # noqa: E501
        module_name = importlib.util.resolve_name(name, package)
        # Only when the extension itself is missing, not something that it imports
        if isinstance(e, ModuleNotFoundError) and e.name == module_name:
            parent, _, file_name = module_name.rpartition('.')
            file_name += sysconfig.get_config_var('EXT_SUFFIX') or ''
            expected_path = os.path.join(
                next(iter(sys.modules[parent].__path__)), file_name) if parent else file_name
            link = f'{page}#import-failing-without-library-present-on-the-system'
            e.msg += \
                f"\nThe C extension '{expected_path}' isn't present on the " \
                f"system. Please refer to '{link}' for possible solutions"
        if e.path is not None and os.path.isfile(e.path):
            link = f'{page}#import-failing-even-with-library-present-on-the-system'
            e.msg += \
                f"\nThe C extension '{e.path}' failed to be imported while " \
                f"being present on the system. Please refer to '{link}' for " \
                'possible solutions'
        raise
