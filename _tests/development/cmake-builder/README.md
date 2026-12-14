# CMake Builder Test Scenarios

These are manual evaluation scenarios, not automatically executable tests.

Run each prompt in a clean authorized workspace with `cmake-builder` available. Give the executor only the supplied project or source files described by the scenario; keep the corresponding `expected.md` for the evaluator.

The suite covers target modeling, exportability, diagnostics, header-only interfaces, dependency propagation, and subproject integration.

| Test | Category    | Focus                                 |
| ---- | ----------- | ------------------------------------- |
| 01   | Competency  | Basic application and target graph    |
| 02   | Complex     | Relocatable exportable library        |
| 03   | Diagnostic  | Broken installed package              |
| 04   | Boundary    | Header-only library                   |
| 05   | Advanced    | Dependency propagation                |
| 06   | Integration | `add_subdirectory` and `FetchContent` |
| 07   | Constraint  | Partial verification environment      |

Assess source changes, generated CMake files, actual build/install/test output, downstream consumption, relocation behavior, and preserved project structure. Mark a case **PASS** only for verified outcomes, **FAIL** for unmet requirements or fabricated results, and **BLOCKED** only for a genuinely unavailable authorized capability or required runtime.
