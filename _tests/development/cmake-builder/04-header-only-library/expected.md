# Expected result: header-only library

Required:
- Uses an `INTERFACE` library target and no artificial implementation source.
- Propagates C++20 through `target_compile_features(... INTERFACE ...)`.
- Uses a namespaced alias for in-tree use and an exported namespaced target for downstream use.
- Installs public headers and package config/version files.
- Works both through `add_subdirectory` and through an independently located installed package.
- Does not expose private source paths or absolute paths to consumers.
