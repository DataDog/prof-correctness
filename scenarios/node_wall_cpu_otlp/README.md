The OTLP variant of [`node_wall_cpu`](../node_wall_cpu/): the same workload, with dd-trace-js exporting its profiles as OTLP (`OTEL_PROFILES_EXPORTER=otlp`) to a file instead of as pprof.

The expectations mirror `node_wall_cpu`'s, with these differences:
- Each cycle's profiles are in one OTLP request per thread, `profiles_worker_<thread id>_<time>.otlp.pb`, instead of one pprof file per profiler.
- The profile types have the names dd-trace-js's OTLP profiles use: `wall-time`, `cpu-time`, `heap-live-samples`, `heap-live-size`, `alloc-samples`, `alloc-size`.
- The "Non-JS threads" sample has no `os thread id`: dd-trace-js's pprof profiles label it `NA`, which its OTLP profiles leave out, as `thread.id` is an integer. The Datadog backend adds `NA` when it converts them.
