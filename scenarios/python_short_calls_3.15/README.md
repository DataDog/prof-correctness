# Wiped-frame regression gate (Python 3.15, PROF-17428)

Same workload and expectations as `python_short_calls_3.14`. See that README for details.

**Wheel-only** -- requires `DDTRACE_INSTALL_URL`; excluded from plain `main` CI.

```sh
export DDTRACE_INSTALL_URL="https://dd-trace-py-builds.s3.amazonaws.com/<sha>/install.sh"
TEST_SCENARIOS='python_short_calls_3\.15' go test -v -run TestScenarios
```
