# Security

`awscope` interacts with AWS accounts through the standard AWS SDK credential
chain. The project must not store AWS credentials or copy secrets into logs.

## Reporting a vulnerability

Please open a private security advisory on GitHub or contact the maintainer.

## Security expectations

- Do not print secret values.
- Do not persist credentials.
- Keep write actions disabled unless they include explicit confirmation.
- Treat account IDs, ARNs, tags, and resource names as potentially sensitive.
