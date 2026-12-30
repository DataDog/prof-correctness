# Python downstream scenarios (dd-trace-py)

Twenty-two scenarios across **3.14** and **3.15** are the default set when
dd-trace-py triggers downstream CI. The gevent pair is parked: greenlet cp315
needs `_PyGC_VisitFrameStack` (3.15b2+). The 3.15 image is `python:3.15.0rc2`.

These suites stay as everyday correctness checks. The old 3.14-vs-3.15
capture-compare job is retired now that 3.15 profiling ships in dd-trace-py
v4.17. Making the suites required comes in later PRs.

| Family | 3.14 | 3.15 | Asserts |
|--------|------|------|---------|
| cpu | `python_cpu_3.14` | `python_cpu_3.15` | cpu-time |
| alloc | `python_alloc_3.14` | `python_alloc_3.15` | alloc-space/samples |
| asyncio | `python_asyncio_3.14` | `python_asyncio_3.15` | wall-time + task name |
| native-cpu | `python_native_cpu_3.14` | `python_native_cpu_3.15` | cpu-time + wall-time (C ext) |
| deep-stack | `python_deep_stack_3.14` | `python_deep_stack_3.15` | cpu-time |
| gil-contention | `python_gil_contention_3.14` | `python_gil_contention_3.15` | cpu-time + wall-time |
| uvloop | `python_uvloop_3.14` | `python_uvloop_3.15` | wall-time + task name (3.15 from sdist) |
| gevent | `python_gevent_3.14` | `python_gevent_3.15` | parked (greenlet needs 3.15b2+) |
| exceptions | `python_exceptions_3.14` | `python_exceptions_3.15` | exception-samples |
| async-gen | `python_async_gen_3.14` | `python_async_gen_3.15` | wall-time |
| lock | `python_lock_3.14` | `python_lock_3.15` | lock-acquire/release |
| live-heap | `python_live_heap_3.14` | `python_live_heap_3.15` | heap-space + heap-live-samples (wheel-only) |
| short-calls | `python_short_calls_3.14` | `python_short_calls_3.15` | cpu-time (PROF-17428: wiped-frame regression) |

Feature-specific pairs (mem_domain) land in follow-up PRs.

## Default regexp

```
python_(cpu|alloc|asyncio|native_cpu|deep_stack|gil_contention|uvloop|exceptions|async_gen|lock|live_heap|short_calls)_3\.(14|15)
```

dd-trace-py currently passes a smaller subset
(`python_(mem_domain|exceptions|async_gen|lock)_3\.(14|15)`). Override via
`workflow_dispatch` → `test_scenarios` on
[`downstream-python.yml`](../../.github/workflows/downstream-python.yml).

## Wheels & CI

Builds use [`base_images/Dockerfile.python-wheel`](../../base_images/Dockerfile.python-wheel)
with `DDTRACE_INSTALL_URL` (S3 wheel from downstream CI).

- `python` — older (non-3.14/3.15) Python scenarios, latest dd-trace-py `main` S3 build
- `python_3_14` / `python_3_15` — 3.14/3.15 suites, latest dd-trace-py `main` S3 build (soft via `continue_on_error` on `test.yml` for now)

## Local run

```sh
export DDTRACE_INSTALL_URL="https://dd-trace-py-builds.s3.amazonaws.com/<commit-sha>/install.sh"
TEST_SCENARIOS='python_(cpu|alloc|asyncio|native_cpu|deep_stack|gil_contention|uvloop|exceptions|async_gen|lock|live_heap)_3\.(14|15)' go test -v -run TestScenarios
```

See [README](../../README.md#downstream-from-dd-trace-py).
