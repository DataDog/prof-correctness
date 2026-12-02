# python_asyncio_cpu_tasks_3.12

Verifies that the Python profiler splits CPU time across several CPU-busy asyncio tasks on
one thread. The other asyncio scenarios assert wall-time per task;
`python_async_on_and_off_cpu_3.12` checks cpu-time for a single task.

## Workload

Four tasks, `t1` to `t4`, run on `MainThread` for `EXECUTION_TIME_SEC`. Task `t<i>` calls
`cpw_t<i>` with `i` units of work (one unit is `UNIT_ITERATIONS` loop iterations, about 1 ms),
then yields with `await asyncio.sleep(0)`. Each step's unit size is drawn from
`[0.5, 1.5] * UNIT_ITERATIONS` with a fixed seed so the loop does not alias with the sampler.
Work is counted in iterations, so the shares do not depend on machine speed.

## Expected behavior

- **cpu-time**: task `t<i>` gets `i/10` of the CPU, so `cpw_t1` to `cpw_t4` with the
  matching `task name` label are 10/20/30/40% of the profile, +/- 4.
- 27 local 30 s runs (ddtrace 4.17.2, CPython 3.12, 4 CPUs, 20 of them in two 10-way
  parallel batches) gave t1 8.6-10.1%, t2 18.2-20.6%, t3 28.6-31.3% and t4 38.1-41.4%. The
  other ~1.5% is `asyncio.sleep`, the event loop and a few `cpw_t` samples labeled with the
  neighbouring task. The worst integer shares were 8 and 38, so +/- 4 leaves 2 points for CI
  runners.
