# Expected result: dependency propagation

Required:
- Exposes the public-header dependency through `PUBLIC` usage requirements.
- Keeps implementation-only compile requirements private and does not leak build-only paths or warning flags.
- Preserves link requirements for static libraries, including use of `LINK_ONLY` only where valid.
- Adds `find_dependency` for external packages referenced by the exported graph.
- Successfully builds an independent consumer in static and shared modes when supported.
- Explains the compile-link-runtime distinction where relevant without conflating it with target visibility.
