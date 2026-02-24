import multiprocessing
import time
import sys

def worker(num):
    end_time = time.time() + 300
    while time.time() < end_time:
        _ = num * num

if __name__ == "__main__":
    cores = multiprocessing.cpu_count()
    processes = []
    for i in range(cores):
        p = multiprocessing.Process(target=worker, args=(i,))
        processes.append(p)
        p.start()
    print("Workers running...")
    for p in processes:
        p.join()
