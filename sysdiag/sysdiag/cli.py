import argparse
import json
import os
import shutil
import sys

def collect_diagnostics(min_disk_gb: float = 1.0) -> dict:
    total, used, free = shutil.disk_usage(os.getcwd())
    free_gb = round(free / (1024 ** 3), 2)
    total_gb = round(total / (1024 ** 3), 2)

    tools = {
        tool: shutil.which(tool) or "not found"
        for tool in ("python", "python3", "pip", "git")
    }

    env_vars = {
        key: os.environ.get(key, "not set")
        for key in ("PATH", "VIRTUAL_ENV", "HOME", "USER")
    }

    healthy = free_gb >= min_disk_gb
    return {
        "status": "OK" if healthy else "WARNING",
        "python_version": sys.version.split()[0],
        "disk_space": {
            "total_gb": total_gb,
            "free_gb": free_gb,
            "min_required_gb": min_disk_gb,
        },
        "developer_tools": tools,
        "environment_variables": env_vars,
    }

def main() -> int:
    parser = argparse.ArgumentParser(description="System & Environment Diagnostics CLI")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    parser.add_argument("--min-disk", type=float, default=1.0, help="Minimum free GB")
    args = parser.parse_args()

    report = collect_diagnostics(min_disk_gb=args.min_disk)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"=== System Diagnostics [{report['status']}] ===")
        print(f"Python Version : {report['python_version']}")
        print(f"Free Disk Space: {report['disk_space']['free_gb']} GB / {report['disk_space']['total_gb']} GB")
        print("Developer Tools:")
        for tool, path in report["developer_tools"].items():
            print(f"  - {tool}: {path}")

    return 0 if report["status"] == "OK" else 1

if __name__ == "__main__":
    sys.exit(main())
