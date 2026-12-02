"""Four CPU-bound asyncio tasks on one thread: task t<i> burns i units in cpw_t<i> per step, then yields."""

import asyncio
import os
import random

# One unit of work, about 1 ms. The shares depend only on the 1:2:3:4 ratio, not on machine speed.
UNIT_ITERATIONS = 20_000

# Per-step unit sizes, uniform in [0.5, 1.5] units, so the loop does not alias with the fixed-rate
# sampler. Every task walks the same sequence from its own offset (97 * i).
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


async def task(i: int, stop: asyncio.Event) -> None:
    work = WORK[i]
    k = 97 * i
    while not stop.is_set():
        work(i * STEP_SIZES[k % len(STEP_SIZES)])
        k += 1
        await asyncio.sleep(0)


async def main() -> None:
    execution_time_sec = float(os.environ.get("EXECUTION_TIME_SEC", "30"))
    stop = asyncio.Event()
    tasks = [asyncio.create_task(task(i, stop), name=f"t{i}") for i in WORK]
    await asyncio.sleep(execution_time_sec)
    stop.set()
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
