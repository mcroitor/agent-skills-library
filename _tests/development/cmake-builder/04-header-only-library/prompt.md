Configure the supplied C++20 header-only template library for:

- Direct inclusion through `add_subdirectory`
- Standalone installation
- Consumption through `find_package(... CONFIG REQUIRED)`
- An exported target whose name follows the project package namespace

Do not introduce compiled implementation files. Public headers may live under `include/<pkg>/`; downstream consumers must automatically receive the C++20 language requirement.
