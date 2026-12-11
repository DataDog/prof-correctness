FROM node:26-bullseye

# Give everyone write permissions in /app because profile is written here
RUN mkdir /app && chmod a+rwX /app
WORKDIR /app

# The workload of node_allocations, profiled as OTLP
COPY ./scenarios/node_allocations/* ./
RUN chmod 755 /app/*
# The harness passes the build time, so that the profiler is reinstalled rather than taken from the build cache
ARG CACHE_DATE=2026-12-11_00:00:00
RUN npm install

ENV EXECUTION_TIME_SEC="10"
# The file exporter writes each cycle's OTLP request as <prefix>profiles_worker_<thread id>_<time>.otlp.pb
ENV DD_PROFILING_PPROF_PREFIX="/app/data/"
ENV DD_PROFILING_EXPORTERS=file
ENV OTEL_PROFILES_EXPORTER=otlp
ENV DD_PROFILING_ENABLED=1
ENV DD_TRACING_ENABLED=0
ENV DD_REMOTE_CONFIGURATION_ENABLED=0
# Disable telemetry: its beforeExit HTTP request allocates thousands of small
# objects that dominate the heap snapshot and skew percentage assertions.
ENV DD_INSTRUMENTATION_TELEMETRY_ENABLED=false
ENV DD_PROFILING_PROFILERS=space
ENV DD_PROFILING_ALLOCATION_ENABLED=1
ENV DD_TRACE_DEBUG=1
CMD node --expose-gc -r dd-trace/init main.js
