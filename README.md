
# DevOpsGuard

DevOpsGuard is a Python-based CLI tool that validates
AWS region configuration before deployment.

## Features

- Validate the configured AWS region
- Detect unauthorized regions
- Return exit codes for CI/CD integration
- Run automated Python unit tests

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

```bash
devopsguard --version
devopsguard check-region
devopsguard check-region --allowed ap-southeast-1
```

## Testing

```bash
python -m unittest discover -s tests -v
```

## Important

This tool checks the configured AWS CLI region.
It does not enforce AWS IAM policies or inspect
Terraform provider configurations.

## Author

DevOpsGuard Project
