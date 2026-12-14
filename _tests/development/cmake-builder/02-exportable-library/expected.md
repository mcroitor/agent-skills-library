# Expected result: exportable library

Required:
- Supports static/shared selection and an independent build-tree alias namespace.
- Uses standard install directories and namespace-qualified exported targets.
- Generates package config and version config files with no absolute source/build/install-prefix paths.
- Installs public headers and a consumer-compatible target.
- Moves a staged installation to a different prefix and successfully consumes it in an independent consumer project.
- Forbids the consumer from finding or compiling against the original source/build tree.
- Reports actual configure, build, install, relocation, consumer configure/build, and test outcomes.
