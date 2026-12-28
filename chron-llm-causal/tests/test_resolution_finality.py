"""I5 RESOLUTION-FINAL (ADR-009, PROPOSED): one txid has at most one outcome."""

import pytest
from causal_kernel.bridge.wal_triad_bridge import (
    ConflictHaltError,
    WALTriadIndex,
    join_canonical_history,
)

P = {"node": "A"}


def _index(*frame_types):
    idx = WALTriadIndex()
    for seq, frame_type in enumerate(frame_types, 1):
        idx.attach(1, P, frame_type, sequence=seq)
    return idx


def test_commit_after_abort_halts_and_never_becomes_canonical():
    idx = _index("PREPARED", "ABORTED")
    with pytest.raises(ConflictHaltError, match="TXID_RESOLUTION_CONFLICT"):
        idx.attach(1, P, "COMMITTED", sequence=3)
    assert idx.halted
    assert idx.replay_set() == []
    assert join_canonical_history(idx, [])["verdict"] == "HALTED"


def test_abort_after_commit_halts_and_records_no_abort():
    idx = _index("PREPARED", "COMMITTED")
    with pytest.raises(ConflictHaltError, match="TXID_RESOLUTION_CONFLICT"):
        idx.attach(1, P, "ABORTED", sequence=3)
    assert idx.halted
    assert idx.aborted_frames() == []
    assert join_canonical_history(idx, [1])["verdict"] == "HALTED"


def test_halt_is_sticky_for_other_txids():
    idx = _index("PREPARED", "ABORTED")
    with pytest.raises(ConflictHaltError):
        idx.attach(1, P, "COMMITTED", sequence=3)
    with pytest.raises(ConflictHaltError):
        idx.attach(2, {"node": "B"}, "PREPARED", sequence=4)


@pytest.mark.parametrize("outcome, replay", [("COMMITTED", [1]), ("ABORTED", [])])
def test_repeating_the_same_outcome_is_not_a_conflict(outcome, replay):
    idx = _index("PREPARED", outcome, outcome)
    assert not idx.halted
    assert idx.replay_set() == replay


def test_opposite_outcomes_of_different_txids_do_not_conflict():
    idx = _index("PREPARED", "ABORTED")
    idx.attach(2, {"node": "B"}, "COMMITTED", sequence=3)
    assert not idx.halted
    assert idx.replay_set() == [2]
