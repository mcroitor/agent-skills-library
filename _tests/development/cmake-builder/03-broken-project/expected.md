# Expected result: broken-project diagnosis

Required:
- Finds and removes absolute source/build/developer paths from exported interfaces and config files.
- Corrects `PUBLIC`/`PRIVATE`/`INTERFACE` usage requirements and transitive dependencies.
- Adds missing public headers to installation and corrects package namespace or target names.
- Uses `find_dependency` or equivalent for external packages referenced by the exported dependency graph.
- Verifies the fixed package in an independent consumer, including relocation if required by the scenario fixture.
- Makes only minimal necessary changes and preserves the public API and existing structure.
- Describes root causes and reports executed configure/build/install/consumer commands.
