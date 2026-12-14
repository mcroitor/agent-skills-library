Create a modern CMake build system in the supplied project workspace for a C++20 command-line application.

The project contains a reusable core library, an executable, and unit tests. Support Debug and Release configurations, provide configure/build/test presets when supported by the project CMake version, and preserve all existing C++ source files.

Deliverable requirements:
- Model the core library and executable as explicit targets with clear public/private usage requirements.
- Add a working test target and make test discovery and execution explicit.
- Keep build artifacts out of the source tree and configure the project with an out-of-source build.
- Use target-based CMake commands rather than global include/link/compile-definition commands.
- Report the exact configure, build, and test commands and actual outcomes.
