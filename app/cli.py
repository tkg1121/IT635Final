"""Simple CLI for querying the MongoDB CMDB final project."""

from __future__ import annotations

import argparse
import json
from typing import Any

from .db import get_database


def print_json(document: Any) -> None:
    print(json.dumps(document, indent=2, default=str))


def list_hosts() -> None:
    database = get_database()
    cursor = database.hosts.find(
        {},
        {
            "_id": 0,
            "host_id": 1,
            "hostname": 1,
            "primary_ip": 1,
            "operating_system": 1,
            "virtualization_type": 1,
        },
    ).sort("hostname", 1)

    for document in cursor:
        print_json(document)


def show_users(host_id: str) -> None:
    database = get_database()
    cursor = database.users.find(
        {"host_id": host_id},
        {"_id": 0, "username": 1, "uid": 1, "shell": 1, "disabled": 1},
    ).sort("uid", 1)

    for document in cursor:
        print_json(document)


def show_storage(host_id: str) -> None:
    database = get_database()
    cursor = database.storage_volumes.find(
        {"host_id": host_id},
        {"_id": 0, "mount_point": 1, "filesystem_type": 1, "total_gb": 1, "used_gb": 1, "usage_percent": 1},
    ).sort("mount_point", 1)

    for document in cursor:
        print_json(document)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Query the MongoDB CMDB final project.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list-hosts", help="List host records.")

    users_parser = subparsers.add_parser("show-users", help="Show users for a host.")
    users_parser.add_argument("--host-id", required=True, help="Host ID such as host-vm-117.")

    storage_parser = subparsers.add_parser("show-storage", help="Show storage volumes for a host.")
    storage_parser.add_argument("--host-id", required=True, help="Host ID such as host-vm-117.")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "list-hosts":
        list_hosts()
        return
    if args.command == "show-users":
        show_users(args.host_id)
        return
    if args.command == "show-storage":
        show_storage(args.host_id)
        return

    parser.error("Unknown command.")


if __name__ == "__main__":
    main()
