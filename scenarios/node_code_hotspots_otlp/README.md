The OTLP variant of [`node_code_hotspots`](../node_code_hotspots/): the same workload, with dd-trace-js exporting its profiles as OTLP (`OTEL_PROFILES_EXPORTER=otlp`) to a file instead of as pprof.

The expectations mirror `node_code_hotspots`'s, with these differences:
- Each cycle's profiles are in one OTLP request per thread, `profiles_worker_<thread id>_<time>.otlp.pb`, instead of one pprof file per profiler.
- The profile types have the names dd-trace-js's OTLP profiles use: `wall-time`, `cpu-time`, `heap-live-samples`, `heap-live-size`, `alloc-samples`, `alloc-size`.
