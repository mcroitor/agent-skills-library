# Expected result: subproject integration

Required:
- Introduces no global compiler flag changes or directory-wide link/include modifications.
- Does not force `BUILD_SHARED_LIBS`, test builds, examples, or install behavior in the parent.
- Guards optional tests, examples, and installation behavior appropriately.
- Avoids target-name and option-name collisions and preserves a clear project/API namespace.
- Works independently as a standalone build and as an embedded subproject.
- Respects parent dependency resolution and does not fetch or install unrelated resources unexpectedly.
