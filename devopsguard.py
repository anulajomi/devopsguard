
import argparse
import os
import subprocess

VERSION = "0.1.0"


def get_aws_region():
    # Environment variables take precedence.
    region = (
        os.environ.get("AWS_REGION")
        or os.environ.get("AWS_DEFAULT_REGION")
    )

    if region:
        return region

    # Fall back to the configured AWS CLI region.
    result = subprocess.run(
        ["aws", "configure", "get", "region"],
        capture_output=True,
        text=True,
        check=False
    )

    if result.returncode != 0:
        return None

    return result.stdout.strip() or None


def check_region(allowed_region):
    try:
        current_region = get_aws_region()
    except FileNotFoundError:
        print("ERROR: AWS CLI is not installed.")
        return 1

    if current_region == allowed_region:
        print(f"PASS: AWS region is {current_region}")
        return 0

    print("FAIL: AWS region validation failed.")
    print(f"Current region: {current_region or 'Not set'}")
    print(f"Allowed region: {allowed_region}")
    return 1


def main():
    parser = argparse.ArgumentParser(
        description="DevOpsGuard - AWS safety checks"
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"DevOpsGuard {VERSION}"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    region_parser = subparsers.add_parser(
        "check-region",
        help="Validate the configured AWS region"
    )
    region_parser.add_argument(
        "--allowed",
        default="ap-southeast-1",
        help="Allowed AWS region"
    )

    args = parser.parse_args()

    if args.command == "check-region":
        return check_region(args.allowed)

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
