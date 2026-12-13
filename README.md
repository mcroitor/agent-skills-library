# Skills Library

<p align="center"><img src="./asl_logo.png" alt="Agent Skills Library logo" width="360"></p>

Collection of skills for AI agents.

- [AI](./ai/) - skills for working with artificial intelligence
- [common](./common/) - common skills for all agents
- [development](./development/) - skills for software development
- [documents](./documents/) - skills for creating and managing documentation (OCR, translation, structuring, technical docs, etc.)
- [education](./education/) - skills for learning, education content creation and evaluation
- [testing](./testing/) - skills for testing and QA
- [design](./design/) - skills for information system architecture and interface design

## Skill Catalog

Browse the complete categorized catalog in [English](./_docs/skills.md) or [Russian](./_docs/skills.ru.md).

## Pipelines

Pipelines describe multi-stage workflows that coordinate skills, define stage handoffs, and set quality gates.

- [Scientific Article Preparation](./_pipelines/write-an-article/AGENTS.md) - defines the workflow from research framing and source discovery through analysis, article preparation, and independent review, including revision and completion criteria.
- [Quiz Creation](./_pipelines/create-a-quiz/AGENTS.md)
- [C++ Desktop Application Development](./_pipelines/develop-cpp-desktop/AGENTS.md)
- [C++ Library Development](./_pipelines/develop-cpp-library/AGENTS.md)
- [Web Application Development (draft)](./_pipelines/develop-web-app/AGENTS.md)

To use a pipeline, ask the agent to follow its linked instructions and supply the required inputs. Skills must be available to the relevant executor; a repository copy alone is not sufficient. See the [pipeline specification](./agents.spec.md) for dependency handling and execution rules.

## Skill Tests

Skill tests are reusable prompt scenarios. Use them to manually check whether a skill follows its instructions across representative cases; these prompt files are evaluation scenarios, not automatically executable tests.

- [Research Source Finder test scenarios](./_tests/documents/research-source-finder/) - cover direct comparative research, an interdisciplinary topic with structured metadata export, and a narrow topic where few or no directly relevant sources may exist.
- [SQLite Database Developer test scenarios](./_tests/development/sqlite-db-developer/) - cover schema design, concurrency, backup, compatibility, and security.
- [CMake Builder test scenarios](./_tests/development/cmake-builder/) - cover target graphs, exportability, relocation, dependency propagation, and subproject integration.

## Install and Use Skills

See the [English guide](./_docs/usage.md) or [Russian guide](./_docs/usage.ru.md) for installation, usage examples, dependencies, and extension guidance.
