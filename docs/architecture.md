# Architecture

`awscope` is split into four layers.

## CLI layer

`awscope.cli` owns Typer commands and plain terminal output.

It should not contain AWS API parsing logic.

## TUI layer

`awscope.tui` owns Textual screens, widgets, bindings, and notifications.

It should not call boto3 directly. The TUI asks the registry for adapters and
renders `Resource` objects.

## AWS integration layer

`awscope.aws.session` creates boto3 sessions and clients from the standard AWS
credential chain.

`awscope.aws.services` contains one adapter per resource type. Adapters convert
AWS SDK responses into stable `Resource` models.

## Domain layer

`awscope.models` contains small data structures shared by the CLI, TUI, and AWS
adapters.

## Adding a service

1. Add an adapter in `src/awscope/aws/services/`.
2. Register it in `src/awscope/registry.py`.
3. Add fake-client tests in `tests/`.
4. Document the new service in `README.md`.
