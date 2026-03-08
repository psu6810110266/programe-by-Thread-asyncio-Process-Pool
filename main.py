"""
Heavy Number Calculator
Demonstrates asyncio, threading, and process pool in Python
"""

import asyncio
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


# ─────────────────────────────────────────
#  CPU-heavy functions (run in process pool)
# ─────────────────────────────────────────

def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def find_primes_in_range(start: int, end: int) -> list[int]:
    """Find all prime numbers in [start, end]."""
    return [n for n in range(start, end + 1) if is_prime(n)]


def fibonacci(n: int) -> int:
    """Calculate the nth Fibonacci number (iterative)."""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_list(count: int) -> list[int]:
    """Generate a list of the first `count` Fibonacci numbers."""
    return [fibonacci(i) for i in range(count)]


# ─────────────────────────────────────────
#  Threading demo — runs tasks concurrently
#  with I/O-bound style (sleep simulation)
# ─────────────────────────────────────────

def threaded_task(task_id: int, numbers: list[int]) -> None:
    """A task that checks primes and prints results using a thread."""
    primes = [n for n in numbers if is_prime(n)]
    print(f"  [Thread-{task_id}] primes in {numbers}: {primes}")


def run_with_threads() -> None:
    print("\n🧵  Threading Demo")
    print("-" * 40)

    chunks = [
        list(range(1, 51)),
        list(range(51, 101)),
        list(range(101, 151)),
        list(range(151, 201)),
    ]

    threads = []
    start = time.perf_counter()

    for idx, chunk in enumerate(chunks, start=1):
        t = threading.Thread(target=threaded_task, args=(idx, chunk))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    elapsed = time.perf_counter() - start
    print(f"  ✅ All threads done in {elapsed:.3f}s")


# ─────────────────────────────────────────
#  Process Pool demo — CPU-heavy workload
# ─────────────────────────────────────────

def _find_primes_unpacked(args: tuple) -> list[int]:
    """Picklable wrapper for ProcessPoolExecutor.map."""
    return find_primes_in_range(*args)


def run_with_process_pool() -> None:
    print("\n⚙️   Process Pool Demo")
    print("-" * 40)

    ranges = [
        (1, 500),
        (501, 1000),
        (1001, 1500),
        (1501, 2000),
    ]

    start = time.perf_counter()
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(_find_primes_unpacked, ranges))

    all_primes = [p for chunk in results for p in chunk]
    elapsed = time.perf_counter() - start
    print(f"  Found {len(all_primes)} primes in range 1–2000")
    print(f"  ✅ Process pool done in {elapsed:.3f}s")


# ─────────────────────────────────────────
#  asyncio demo — concurrent coroutines
# ─────────────────────────────────────────

async def async_fibonacci_task(task_id: int, n: int) -> int:
    """Async coroutine: calculate fibonacci(n) inside a thread pool."""
    print(f"  [async-{task_id}] starting fibonacci({n})...")
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, fibonacci, n)
    print(f"  [async-{task_id}] fibonacci({n}) = {result}")
    return result


async def async_prime_task(task_id: int, start: int, end: int) -> list[int]:
    """Async coroutine: find primes in a range inside a process pool."""
    print(f"  [async-{task_id}] finding primes {start}–{end}...")
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, find_primes_in_range, start, end)
    print(f"  [async-{task_id}] found {len(result)} primes in {start}–{end}")
    return result


async def run_with_asyncio() -> None:
    print("\n⚡  asyncio Demo")
    print("-" * 40)

    start = time.perf_counter()

    # Run fibonacci and prime tasks concurrently
    fib_tasks = [
        async_fibonacci_task(1, 30),
        async_fibonacci_task(2, 35),
        async_fibonacci_task(3, 40),
    ]
    prime_tasks = [
        async_prime_task(4, 1, 1000),
        async_prime_task(5, 1001, 2000),
    ]

    results = await asyncio.gather(*fib_tasks, *prime_tasks)

    elapsed = time.perf_counter() - start
    print(f"  ✅ asyncio tasks done in {elapsed:.3f}s")
    return results


# ─────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────

def main() -> None:
    print("=" * 50)
    print("  Heavy Number Calculator")
    print("  asyncio + threading + process pool")
    print("=" * 50)

    # 1. Threading
    run_with_threads()

    # 2. Process Pool
    run_with_process_pool()

    # 3. asyncio
    asyncio.run(run_with_asyncio())

    print("\n🎉 All demos completed!")


if __name__ == "__main__":
    main()