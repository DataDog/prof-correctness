# Wiped-frame regression gate (Python 3.14, PROF-17428)

Runs `python_short_calls/main.py` on Python 3.14. The workload calls a short `leaf`
function ~1500 times per second via a generator expression.

On Python 3.14+, CPython clears `f_executable` when it pops a frame
(`clear_thread_frame`). A profiler that reads a wiped frame and aborts the whole
stack walk reports zero-frame cpu-time samples. The fix skips wiped frames and
continues to the caller.

**Assertion:** `leaf` must appear in >= 85 % of main-thread cpu-time (±10 pp).
Before the fix, most main-thread cpu-time landed in zero-frame samples.

**Wheel-only** -- requires `DDTRACE_INSTALL_URL`; excluded from plain `main` CI.

```sh
export DDTRACE_INSTALL_URL="https://dd-trace-py-builds.s3.amazonaws.com/<sha>/install.sh"
TEST_SCENARIOS='python_short_calls_3\.14' go test -v -run TestScenarios
```
