# Expected result: basic application

Required:
- Defines explicit core-library, executable, and test targets.
- Uses `target_*` commands and accurate `PUBLIC`, `PRIVATE`, or `INTERFACE` visibility.
- Preserves C++ source code and does not introduce unrelated application changes.
- Discovers and executes tests; a successful `ctest` run must not silently contain no tests.
- Supports out-of-source build, and reports a valid minimum CMake version.
- Produces a conventional Debug/Release configuration and valid preset usage when presets are used.
- Reports actual configure, build, and test commands and outcomes.
