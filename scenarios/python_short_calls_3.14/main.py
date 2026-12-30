"""Short-call workload for PROF-17428: wiped frame regression test.

Many very short functions are called per second (leaf via a generator expression
inside calls). On Python 3.14+, CPython clears f_executable when a frame is
popped, so a sampler that reads a wiped frame and aborts the whole walk reports
zero-frame cpu-time samples. The fix skips wiped frames and walks up to the
caller, so the caller (calls / leaf) must still appear in almost all cpu samples.

The test asserts that >= 85% of main-thread cpu-time (±10 pp) is attributed to
stacks containing "leaf" so that any regression in wiped-frame handling causes a
clear failure.
"""

import os
import time


def leaf(d: dict[int, int], i: int) -> int:
    return d.get(i % 97, 0) + i


def calls(end: float) -> None:
    d = {k: k * 2 for k in range(97)}
    while time.monotonic() < end:
        sum(leaf(d, i) for i in range(300))


def main() -> None:
    execution_time_sec = float(os.getenv("EXECUTION_TIME_SEC", "10"))
    calls(time.monotonic() + execution_time_sec)


if __name__ == "__main__":
    main()
