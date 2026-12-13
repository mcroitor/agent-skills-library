Diagnose and minimally correct the supplied CMake project.

The project builds in the developer environment but fails when installed and consumed by another project. Preserve the public API and existing project structure.

The evaluator expects investigation of at least absolute build/interface paths, incorrect dependency visibility, missing transitive dependencies, namespace mismatch, missing installed headers, and reliance on the local developer environment.

Create or update an independent consumer and prove both static/shared consumption when the project supports both. Do not report success unless the installed package is actually built and consumed.
