Refactor the supplied standalone CMake library so it can also be embedded in a larger project through `add_subdirectory` or `FetchContent`.

Preserve standalone builds and keep parent-project control over:

- Compiler flags
- Testing
- Dependency resolution
- Build configuration

Do not modify the parent project beyond the integration point. A standalone build must remain independently usable.
