# Contributing

Thanks for considering a contribution to `awscope`.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Quality checks

```bash
ruff check .
mypy src tests
pytest
```

## Design rules

- Keep AWS service logic inside `src/awscope/aws/services/`.
- Do not call boto3 directly from the TUI.
- Keep the default behavior read-only.
- Add tests with fake clients for every adapter.
- Prefer small, focused PRs.

## Commit style

Use clear commit messages:

```text
feat: add lambda function adapter
fix: handle missing ec2 tags
docs: document profile selection
```
