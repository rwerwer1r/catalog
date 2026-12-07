# Catalog

Reusable Rulesync skills and rules, independent references and templates maintained by **rwerwer1r**.

Browse the [source assets](src/README.md) or [maintenance documentation](docs/README.md). Repository-local configuration lives in `.rulesync/`; the [Rulesync export](src/rulesync/README.md) is selected explicitly by consumers at reviewed revisions.

Run `mise run setup` to install the pinned tools, generate agent assets, and register Git hooks. Run `mise run --skip-tools check` to verify the installed environment. Use `mise run update`, `mise run sync`, and `mise run format` for maintenance.

See [generation and consumption](docs/development/consumption.md) and [development checks](docs/development/validation.md).
