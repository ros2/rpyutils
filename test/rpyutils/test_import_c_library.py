# Copyright 2026 Open Source Robotics Foundation, Inc.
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

from pathlib import Path
import sys
import sysconfig

import pytest
from rpyutils import import_c_library


@pytest.fixture
def package(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
    path = tmp_path / 'rpyutils_test_pkg'
    path.mkdir()
    (path / '__init__.py').touch()
    (path / '_needs_dependency.py').write_text('import rpyutils_missing_dependency\n')
    monkeypatch.syspath_prepend(str(tmp_path))
    # Don't reuse the package imported from an earlier test's directory
    monkeypatch.delitem(sys.modules, path.name, raising=False)
    return path


@pytest.mark.parametrize('name', ['._missing', 'rpyutils_test_pkg._missing'])
def test_missing_extension_in_package(package: Path, name: str) -> None:
    with pytest.raises(ModuleNotFoundError) as info:
        import_c_library(name, package.name)
    expected = package / ('_missing' + sysconfig.get_config_var('EXT_SUFFIX'))
    assert f"'{expected}' isn't present" in info.value.msg
    assert '/Get-Started/Installation/Installation-Troubleshooting.html#' in info.value.msg


def test_missing_top_level_extension() -> None:
    with pytest.raises(ModuleNotFoundError) as info:
        import_c_library('rpyutils_missing')
    expected = 'rpyutils_missing' + sysconfig.get_config_var('EXT_SUFFIX')
    assert f"'{expected}' isn't present" in info.value.msg


@pytest.mark.parametrize('name,package_name', [
    ('._needs_dependency', 'rpyutils_test_pkg'),
    ('._missing', 'rpyutils_missing_package'),
])
def test_other_missing_module(package: Path, name: str, package_name: str) -> None:
    with pytest.raises(ModuleNotFoundError) as info:
        import_c_library(name, package_name)
    assert "isn't present" not in info.value.msg


def test_no_extension_suffix(package: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sysconfig, 'get_config_var', lambda _: None)
    with pytest.raises(ModuleNotFoundError):
        import_c_library('._missing', package.name)
