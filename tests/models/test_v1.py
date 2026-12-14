"""
**File:** ``test_v1.py``
**Region:** ``ds-event-stream-py-sdk``

Description
-----------
Basic construction tests for the v1 event models.
"""

from __future__ import annotations

from typing import Any
from uuid import uuid4

import pytest

from ds_event_stream_py_sdk.models.v1 import EventStream


def test_event_stream_constructs_and_sets_md5_hash() -> None:
    """
    Verify the model can be constructed and computes an md5 hash by default.

    Returns:
        None.
    """

    event = EventStream(
        session_id=uuid4(),
        tenant_id=uuid4(),
        event_type="test.event",
        event_source="unit-test",
        created_by="pytest",
        payload={"hello": "world"},
    )

    assert event.md5_hash is not None
    assert isinstance(event.md5_hash, str)
    assert len(event.md5_hash) == 32
    assert event.timestamp.tzinfo is not None


@pytest.mark.parametrize(
    "payload",
    [
        pytest.param({"hello": "world"}, id="object"),
        pytest.param([{"a": 1, "b": 2}], id="list-of-two-key-dicts"),
        pytest.param([{f"k{i}": i for i in range(18)}], id="list-of-18-key-dicts"),
        pytest.param([], id="empty-list"),
        pytest.param("raw-string", id="string"),
        pytest.param(42, id="int"),
        pytest.param(True, id="bool"),
        pytest.param(None, id="none"),
    ],
)
def test_event_stream_round_trip_preserves_arbitrary_json_payload(payload: Any) -> None:
    """
    Verify ``EventStream`` preserves arbitrary JSON payloads through serialize/deserialize
    and computes an md5 hash for non-dict payloads.

    Args:
        payload: Arbitrary JSON payload value to round-trip.

    Returns:
        None.
    """

    event = EventStream(
        session_id=uuid4(),
        tenant_id=uuid4(),
        event_type="test.event",
        event_source="unit-test",
        created_by="pytest",
        payload=payload,
    )

    assert event.md5_hash is not None
    assert isinstance(event.md5_hash, str)
    assert len(event.md5_hash) == 32

    serialized = event.serialize()
    restored = EventStream.deserialize(serialized)

    assert restored.payload == payload
    assert type(restored.payload) is type(payload)
    assert restored.md5_hash == event.md5_hash
