Configure the supplied library with two external dependencies:

- One dependency is exposed through public headers and public API usage.
- One dependency is used exclusively by the implementation.

Support both static and shared builds. Ensure that downstream consumers can link successfully without manually reconstructing the library dependency graph.

Create or update package configuration so downstream `find_package(Package CONFIG REQUIRED)` and the exported target receive all external packages required by the exported dependency graph.
