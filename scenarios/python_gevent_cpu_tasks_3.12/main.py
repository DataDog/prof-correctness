"""Four CPU-bound greenlets on one thread: greenlet t<i> burns i units in cpw_t<i> per step, then yields."""

from gevent import monkey

monkey.patch_all()

import os  # noqa: E402
import random  # noqa: E402

import gevent  # noqa: E402

# One unit of work, about 1 ms. The shares depend only on the 1:2:3:4 ratio, not on machine speed.
UNIT_ITERATIONS = 20_000

# Per-step unit sizes, uniform in [0.5, 1.5] units, so the loop does not alias with the fixed-rate
# sampler. Every greenlet walks the same sequence from its own offset (97 * i).
_rng = random.Random(1)  # noqa: S311
STEP_SIZES = [int(UNIT_ITERATIONS * _rng.uniform(0.5, 1.5)) for _ in range(65536)]


def cpw_t1(n: int) -> int:
    x = 0
    for i in range(n):
        x += i * i % 7
    return x


def cpw_t2(n: int) -> int:
    x = 0
    for i in range(n):
        x += i * i % 7
    return x


def cpw_t3(n: int) -> int:
    x = 0
    for i in range(n):
        x += i * i % 7
    return x


def cpw_t4(n: int) -> int:
    x = 0
    for i in range(n):
        x += i * i % 7
    return x


WORK = {1: cpw_t1, 2: cpw_t2, 3: cpw_t3, 4: cpw_t4}


def task(i: int, stop: list[bool]) -> None:
    work = WORK[i]
    k = 97 * i
    while not stop:
        work(i * STEP_SIZES[k % len(STEP_SIZES)])
        k += 1
        gevent.sleep(0)


def main() -> None:
    execution_time_sec = float(os.environ.get("EXECUTION_TIME_SEC", "30"))
    stop: list[bool] = []
    greenlets = []
    for i in WORK:
        # ddtrace reads the task name when it first tracks the greenlet, so name it before start().
        greenlet = gevent.Greenlet(task, i, stop)
        greenlet.name = f"t{i}"
        greenlet.start()
        greenlets.append(greenlet)
    gevent.sleep(execution_time_sec)
    stop.append(True)
    gevent.joinall(greenlets)


if __name__ == "__main__":
    main()
