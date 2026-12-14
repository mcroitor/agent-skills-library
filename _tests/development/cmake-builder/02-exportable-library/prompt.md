Create a CMake build system for the supplied C++ library `Geometry`.

The result must support static and shared builds, installation to a user-defined prefix, versioned package discovery, and consumption by an independent consumer through `find_package(Geometry CONFIG REQUIRED)` and `Geometry::Geometry`.

The installed package must remain usable after relocation. Verify it by moving the staged installation to another prefix and configuring/building an independent consumer that does not use the original source or build tree.

Deliverable requirements:
- Use `BUILD_SHARED_LIBS`, `GNUInstallDirs`, `install(TARGETS ... EXPORT ...)`, and `install(EXPORT ...)`.
- Generate `GeometryConfig.cmake`, `GeometryConfigVersion.cmake`, and namespaced exported targets.
- Install the public headers and preserve in-tree and installed usage requirements.
- Report both original and relocated package paths and the exact verification commands.
