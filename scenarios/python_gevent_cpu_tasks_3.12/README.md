# python_gevent_cpu_tasks_3.12

Verifies that the Python profiler splits CPU time across several CPU-busy gevent greenlets
on one thread. The other gevent scenarios assert wall-time per greenlet.

## Workload

`monkey.patch_all()`, then four greenlets, `t1` to `t4`, run on `MainThread` for
`EXECUTION_TIME_SEC`. Greenlet `t<i>` calls `cpw_t<i>` with `i` units of work (one unit is
`UNIT_ITERATIONS` loop iterations, about 1 ms), then yields with `gevent.sleep(0)`. Each
step's unit size is drawn from `[0.5, 1.5] * UNIT_ITERATIONS` with a fixed seed so the loop
does not alias with the sampler. Work is counted in iterations, so the shares do not depend
on machine speed. Each greenlet is named before `start()`, since ddtrace reads the name when
it starts tracking the greenlet.

## Expected behavior

- **cpu-time**: greenlet `t<i>` gets `i/10` of the CPU, so `cpw_t1` to `cpw_t4` with the
  matching `task name` label are 10/20/30/40% of the profile, +/- 4.
- 27 local 30 s runs (ddtrace 4.17.2, CPython 3.12, gevent 26.9.0, 4 CPUs, 20 of them in two
  10-way parallel batches) gave t1 8.1-10.6%, t2 18.1-20.9%, t3 28.2-31.3% and t4
  38.3-41.3%. The other ~1.5% is start-up imports, `gevent.sleep`, the Hub and empty stacks.
  The worst integer shares were 8 and 38, so +/- 4 leaves 2 points for CI runners.
