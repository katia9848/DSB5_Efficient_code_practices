#!/usr/bin/env python3
import sys
import resource
import time


def read_file(path: str):
    with open(path, 'r', encoding='utf-8') as fin:
        for line in fin:
            yield line


def main(path: str):
    start = time.time()

    for _ in read_file(path):
        pass

    end = time.time()

    usage = resource.getrusage(resource.RUSAGE_SELF)

    # In Linux/WSL ru_maxrss is in KB
    peak_gb = usage.ru_maxrss / 1024 / 1024

    # CPU time (user + system) in seconds
    cpu_time = usage.ru_utime + usage.ru_stime

    print(f"Peak Memory Usage = {peak_gb:.3f} GB")
    print(f"User Mode Time + System Mode Time = {cpu_time:.2f}s")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise Exception("неправильное количество аргументов")
    main(sys.argv[1])
