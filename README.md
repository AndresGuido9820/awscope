# awscope

`awscope` is a safe, keyboard-driven AWS inspector for the terminal.

It is designed for engineers who need to answer quick operational questions
without opening the AWS Console:

- Which EC2 instances are running in this region?
- What Lambda functions exist in this account?
- Which S3 buckets are visible to my current profile?
- What CloudWatch log groups should I inspect next?

The project is intentionally read-only by default. Future write actions should
be explicit, reviewed, and protected by confirmation flows.

## Why another AWS terminal tool?

There are already strong projects in this space, including `claws`, `taws`,
`awsui`, and older AWS TUI experiments. `awscope` takes a narrower approach:

- safe diagnostics before resource management,
- clean Python architecture for contributors,
- simple adapters per AWS service,
- testable behavior without real AWS credentials,
- useful output in both TUI and plain CLI modes.

## Install for development

```bash
git clone https://github.com/AndresGuido9820/awscope.git
cd awscope
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Usage

Open the interactive terminal UI:

```bash
awscope tui --profile default --region us-east-1
```

List resources from the regular CLI:

```bash
awscope list ec2 --profile default --region us-east-1
awscope list s3
awscope list lambda --region us-east-1
awscope list logs --region us-east-1
```

Show available AWS profiles:

```bash
awscope profiles
```

## Supported services

| Service | Resource | Status |
| --- | --- | --- |
| EC2 | Instances | MVP |
| S3 | Buckets | MVP |
| Lambda | Functions | MVP |
| CloudWatch Logs | Log groups | MVP |

## Safety model

`awscope` starts with a read-only posture:

- no destructive commands in the MVP,
- no credentials are stored by the app,
- AWS authentication is delegated to the standard AWS SDK credential chain,
- every service integration lives behind a small adapter that can be tested
  with fake clients.

## Project status

This repository is in early alpha. The current goal is to provide a small,
high-quality foundation that is easy to extend.

## License

Apache-2.0
