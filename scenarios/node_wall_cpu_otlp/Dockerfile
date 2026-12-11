FROM node:22-bullseye

# Give everyone write permissions in /app because profile is written here
RUN mkdir /app && chmod a+rwX /app
WORKDIR /app

# The workload of node_wall_cpu, profiled as OTLP
COPY ./scenarios/node_wall_cpu/* ./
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
ENV DD_PROFILING_PROFILERS=wall
ENV DD_PROFILING_EXPERIMENTAL_CPU_ENABLED=1
ENV DD_TRACE_DEBUG=1
CMD node -r dd-trace/init main.js
