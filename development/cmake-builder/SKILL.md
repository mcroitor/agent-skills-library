---
name: cmake-builder
description: Design, configure, and troubleshoot modern target-based CMake build systems, dependency management, and library installation and export. Use when writing or refactoring CMakeLists.txt or CMakePresets.json, integrating dependencies via find_package, FetchContent, vcpkg, or Conan, configuring static/shared/header-only library targets, setting up GNUInstallDirs, CMakePackageConfigHelpers, Config.cmake, or CPack packaging, or fixing CMake configure, link, and rpath/export errors. Not for C++ application logic or runtime debugging (use cpp-developer) or CI/CD pipeline authoring (use devops-engineer).
---

# CMake Builder

## Description
A skill for designing, configuring, and troubleshooting modern target-based CMake build systems, dependency integration, and relocatable library installation and export. It covers `CMakeLists.txt`, `CMakePresets.json`, package discovery, `Config.cmake` generation, and CTest/CPack workflows.

## Priority Rules
Prioritize in this order when trade-offs conflict:
1. Correctness of the target dependency graph, transitive visibility, and relocatable exports
2. Reproducibility and cross-platform portability across generators and toolchains
3. Clean separation between build-tree and install-tree interfaces
4. Build speed and configuration simplicity

## When to Use
- Creating or refactoring `CMakeLists.txt` for executables, static/shared libraries, or header-only (`INTERFACE`) libraries
- Integrating third-party or internal dependencies with `find_package`, `FetchContent`, `pkg-config`, `vcpkg`, or `Conan`
- Configuring library installation (`GNUInstallDirs`) and relocatable package exports (`CMakePackageConfigHelpers`, `<Pkg>Config.cmake`, `<Pkg>Targets.cmake`)
- Setting up `CMakePresets.json`, toolchain files, cross-compilation, `rpath` handling, or `CTest` / `CPack` integration
- Diagnosing CMake configure, target-visibility, transitive-link, or downstream `find_package` consumption errors

## Instructions
1. **Apply scope selectively** - apply the following steps according to the requested scope and project type; preserve existing conventions and avoid unrelated build features or infrastructure
2. **Inspect project layout** - identify existing `CMakeLists.txt`, `CMakePresets.json`, toolchain files, target types, minimum CMake version, and dependency managers
3. **Model targets and aliases** - define explicit `add_library` / `add_executable` targets, add `Pkg::Target` `ALIAS` targets for in-tree use, and declare language features via `target_compile_features`
4. **Scope properties and visibility** - assign headers, compile definitions, options, and link libraries using `target_*` commands with accurate `PUBLIC`, `PRIVATE`, and `INTERFACE` visibility and `$<BUILD_INTERFACE:...>` / `$<INSTALL_INTERFACE:...>` generator expressions
5. **Integrate dependencies** - resolve external packages through `find_package(... CONFIG)` or `FetchContent`; use `find_dependency` for external packages whose imported targets are referenced by the exported dependency graph
6. **Configure install and export** - use `GNUInstallDirs`, `install(TARGETS ... EXPORT ...)`, `install(EXPORT ... NAMESPACE Pkg::)`, and `CMakePackageConfigHelpers` (`configure_package_config_file`, `write_basic_package_version_file`) for relocatable consumption
7. **Wire testing and presets** - guard test targets with `include(CTest)` and `BUILD_TESTING`, and define configure/build/test presets only when supported by the project CMake version and requested workflow
8. **Verify end-to-end** - run out-of-source configure, build, tests, installation, and an independent downstream `find_package` smoke check when applicable; report exact results
9. **Verify relocation** - when relocatable installation is required, move the staged installation to a different prefix and consume it from an independent consumer project without relying on the original source tree, build tree, or original install prefix

## Tools and Practices
- `cmake` CLI (`-S`, `-B`, `--build`, `--install`, `--preset`) for out-of-source configuration, building, and staged installation
- `ctest` (`--test-dir`, `--output-on-failure`, `--preset`) for test execution
- `cpack` for archive or installer packaging when distribution packages are required
- `Ninja` / `Ninja Multi-Config` as the default cross-platform generator alongside `Visual Studio` or `Unix Makefiles`
- `vcpkg` or `Conan` toolchain integration via `CMAKE_TOOLCHAIN_FILE` or presets

## Technologies and Standards
- Modern target-based CMake (3.20+ recommended; respect project minimum when lower)
- `CMakePresets.json` with a schema version compatible with the minimum supported CMake version and required preset features
- `GNUInstallDirs` for standard FHS-compliant installation directories
- `CMakePackageConfigHelpers` for relocatable `<Pkg>Config.cmake` and `<Pkg>ConfigVersion.cmake`
- `FetchContent` and `find_package` / `CMakeFindDependencyMacro` (`find_dependency`)
- `CTest` and `CPack`
- Distinguish single-config generators (use `CMAKE_BUILD_TYPE`) from multi-config generators (use configuration-aware build, test, and install commands)

## Best Practices
- Prefer `Ninja` and out-of-source build directories (`build/`) or preset-managed build trees
- Separate public headers (`include/<pkg>/...`) from private implementation headers (`src/...`)
- Guard optional subprojects, examples, and tests with project-prefixed options (for example `<PKG>_BUILD_TESTS`, `<PKG>_BUILD_EXAMPLES`) so `FetchContent` consumers are not forced to build them
- Set `CMAKE_CXX_VISIBILITY_PRESET hidden` and `GenerateExportHeader` (or explicit export macros) for shared libraries to keep symbol exports minimal and ABI-safe
- Use `CMAKE_DEBUG_POSTFIX` or multi-config install layouts when both Debug and Release libraries are installed to one prefix
- Keep `CMakeLists.txt` declarative and minimal; move complex reusable logic into `cmake/*.cmake` modules
- When tests are expected, verify that they are discovered and executed; use `ctest --no-tests=error` where supported and do not interpret zero discovered tests as successful verification

## Constraints
- Do not use legacy directory/global commands (`include_directories`, `link_libraries`, `add_definitions`, `add_compile_options`) when `target_*` equivalents apply
- Do not hardcode absolute filesystem paths in target properties, install rules, or generated `Config.cmake` files
- Preserve dependencies required to consume exported targets, including link-only dependencies of static libraries; do not expose implementation-only compile requirements, warning flags, or build-only paths
- Do not use `file(GLOB ...)` for primary source lists without `CONFIGURE_DEPENDS` and an explicit reason
- Do not omit `COMPATIBILITY` policy in `write_basic_package_version_file` or `find_dependency` calls for transitive `PUBLIC` dependencies in `<Pkg>Config.cmake.in`
- Do not claim configure, build, install, or `ctest` checks passed unless those commands were actually executed

## Input Recovery Rules
- If the minimum CMake version is not specified in the project, default to `cmake_minimum_required(VERSION 3.20)`
- If the library linkage type is not specified, use `add_library(<name> ...)` without hardcoding `STATIC` or `SHARED` so `BUILD_SHARED_LIBS` controls it, unless header-only (`INTERFACE`) is clearly required
- If no dependency manager is specified, prefer `find_package(... CONFIG)` with an optional `FetchContent` fallback only when appropriate for the project
- Ask for clarification only when export namespace, supported platforms/toolchains, or ABI/installation layout constraints materially change the build design

## Supporting Resources
- [`templates/Config.cmake.in`](./templates/Config.cmake.in) - starting point for a relocatable package configuration
- [`templates/CMakePresets.json`](./templates/CMakePresets.json) - baseline configure, build, and test presets
- [`templates/consumer/CMakeLists.txt`](./templates/consumer/CMakeLists.txt) and [`templates/consumer/main.cpp`](./templates/consumer/main.cpp) - minimal downstream project for installed-package verification

Adapt target names, package names, dependencies, preset schema versions, and project conventions before use.

## Output Contract
- Deliver the requested `CMakeLists.txt`, `CMakePresets.json`, `cmake/*Config.cmake.in`, or toolchain files with clean target graphs and install/export rules
- Summarize targets, dependencies, install layout, and presets added or modified
- Report the exact `cmake` configure, build, `cmake --install`, and `ctest` commands run and their outcomes; explicitly list any checks that could not be executed in the current environment
