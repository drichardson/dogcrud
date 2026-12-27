# SPDX-FileCopyrightText: 2025-present Doug Richardson <git@rekt.email>
# SPDX-License-Identifier: MIT

"""
JSON serialization that keeps data as bytes, per the raw-bytes pipeline.
"""

import json
from typing import Any


def loads(data: bytes | str) -> Any:
    return json.loads(data)


def dumps(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode()


def dumps_indented(value: Any, *, sort_keys: bool = False) -> bytes:
    return json.dumps(
        value,
        indent=2,
        sort_keys=sort_keys,
        ensure_ascii=False,
    ).encode()
