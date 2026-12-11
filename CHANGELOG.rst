^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Changelog for package rpyutils
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

0.8.1 (2026-12-11)
------------------
* Fix import_c_library error messages (`#24 <https://github.com/ros2/rpyutils/issues/24>`_)
  Update the troubleshooting links, which moved on rolling and lyrical.
  Name the missing extension file correctly, only report it as missing
  when it is the module that was not found, and don't replace the
  ImportError with another exception.
* Use the SPDX identifier Apache-2.0 in license declarations (`#23 <https://github.com/ros2/rpyutils/issues/23>`_)
  The <license> tags in package.xml and the license= fields in setup.py
  spelled the license as prose ("Apache License 2.0", "Apache License,
  Version 2.0", "Apache 2.0"). Use the SPDX identifier instead so the
  declaration can be matched mechanically. The license itself does not
  change.
  Assisted-by: Claude Code:claude-opus-5 [git, gh]
* Contributors: Michael Carroll

0.8.0 (2026-05-05)
------------------

0.7.2 (2026-04-09)
------------------
* Enforce ament_mypy --ament-strict (`#22 <https://github.com/ros2/rpyutils/issues/22>`_)
* Contributors: Michael Carlstrom

0.7.1 (2025-07-29)
------------------
* fix setuptools deprecations (`#17 <https://github.com/ros2/rpyutils/issues/17>`_)
* Contributors: mosfet80

0.7.0 (2025-04-24)
------------------

0.6.2 (2025-04-18)
------------------
* Add py.typed to Package Data (`#16 <https://github.com/ros2/rpyutils/issues/16>`_)
* Contributors: Michael Carlstrom

0.6.1 (2024-12-20)
------------------
* Add Create py.typed (`#15 <https://github.com/ros2/rpyutils/issues/15>`_)
* Remove CODEOWNERS and mirror-rolling-to-master workflow. (`#13 <https://github.com/ros2/rpyutils/issues/13>`_)
* Contributors: Chris Lalancette, Michael Carlstrom

0.6.0 (2024-10-03)
------------------
* Add types and ament_mypy to rpyutils. (`#12 <https://github.com/ros2/rpyutils/issues/12>`_)
* Contributors: Michael Carlstrom

0.5.0 (2024-04-26)
------------------

0.4.1 (2023-08-21)
------------------
* correct the URL and f-strings format (`#11 <https://github.com/ros2/rpyutils/issues/11>`_)
* Contributors: Chen Lihui

0.4.0 (2023-04-28)
------------------

0.3.2 (2023-02-13)
------------------
* [rolling] Update maintainers - 2022-11-07 (`#10 <https://github.com/ros2/rpyutils/issues/10>`_)
* Contributors: Audrow Nash

0.3.1 (2022-09-13)
------------------
* Mirror rolling to master
* updating maintainer
* Contributors: Audrow Nash, Dharini Dutia

0.3.0 (2022-05-04)
------------------

0.2.1 (2022-03-01)
------------------
* Make sure to call abspath when adding Windows DLL directories. (`#8 <https://github.com/ros2/rpyutils/issues/8>`_)
* Update troubleshooting links to docs.ros.org (`#6 <https://github.com/ros2/rpyutils/issues/6>`_)
* Contributors: Chris Lalancette, Christophe Bedard

0.2.0 (2020-09-11)
------------------
* Create a shared function for importing c libraries (`#4 <https://github.com/ros2/rpyutils/issues/4>`_)
* Add pytest.ini so local tests don't display warning (`#3 <https://github.com/ros2/rpyutils/issues/3>`_)
* Contributors: Chris Lalancette, Emerson Knapp

0.1.0 (2020-05-18)
------------------
* Add context manager for adding DLL directories to the search path (`#2 <https://github.com/ros2/rpyutils/issues/2>`_)
* Add package files and linter tests (`#1 <https://github.com/ros2/rpyutils/issues/1>`_)
* Contributors: Jacob Perron
