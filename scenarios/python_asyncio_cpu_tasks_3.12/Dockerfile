ARG BASE_IMAGE="prof-python-3.12"
FROM $BASE_IMAGE

COPY ./scenarios/python_asyncio_cpu_tasks_3.12/main.py \
    ./scenarios/python_asyncio_cpu_tasks_3.12/requirements.txt \
    /app/
RUN chmod 644 /app/*

WORKDIR /app

RUN pip install -r requirements.txt

ENV EXECUTION_TIME_SEC="30"

ENV DD_PROFILING_ENABLED="true"
ENV DD_PROFILING_MEMORY_ENABLED="false"
ENV _DD_PROFILING_STACK_ADAPTIVE_SAMPLING_ENABLED="false"

CMD ddtrace-run python main.py
