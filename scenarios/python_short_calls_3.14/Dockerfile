# Wiped-frame regression (PROF-17428) on Python 3.14. BASE_IMAGE is resolved
# from the scenario folder suffix (_3.14) when not set inline; see docker_helpers_test.go.
ARG BASE_IMAGE
FROM $BASE_IMAGE

COPY ./scenarios/python_gate/requirements.txt /app/requirements.txt
RUN pip install -r /app/requirements.txt

COPY ./scenarios/python_short_calls_3.14/main.py /app/main.py
WORKDIR /app

ENV EXECUTION_TIME_SEC=10
ENV DD_PROFILING_ENABLED=true
ENV DD_PROFILING_MEMORY_ENABLED=false

CMD ddtrace-run python main.py
