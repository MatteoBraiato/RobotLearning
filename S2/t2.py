import math
import time
import threading
import queue
import matplotlib.pyplot as plt
from statistics import median

RESULT_SIZE = 10000
REPETITIONS = 5
put_times = [0 for _ in range(RESULT_SIZE)]

executionTimes = {
    "sequential": [0 for _ in range(REPETITIONS)],
    "concurrent": [0 for _ in range(REPETITIONS)],
    "sequential_with_delay": [0 for _ in range(REPETITIONS)],
    "concurrent_with_delay": [0 for _ in range(REPETITIONS)]
}

def calc(record):
    value = record["value"]
    return math.sqrt(value**2 + 1)


# perform a sample calculation sequentially, returns the results and the elapsed time in nanoseconds
def sequential(delay=0):
    # init cronometer
    start_time = time.perf_counter_ns()
    
    record = [{"id":i, "value": i} for i in range (RESULT_SIZE)]
    results = [0 for _ in range(RESULT_SIZE)]

    # loop
    for id in range(RESULT_SIZE):
        results[id] = calc(record[id])
        time.sleep(delay)

    # stop cronometer
    elapsed_time = time.perf_counter_ns() - start_time

    return results, elapsed_time



def producer(queue,):
    record = [{"id":i, "value": i} for i in range (RESULT_SIZE)]

    for i in range(RESULT_SIZE):
        start_time = time.perf_counter_ns()
        queue.put(record[i])
        elapsed_time = time.perf_counter_ns() - start_time
        put_times[i] = elapsed_time

    queue.put(None)  # Signal that production is done


def consumer(queue, results, delay=0):
    # main loop
    while True:      
        # get element from the queue
        record = queue.get()

        # artifical delay
        time.sleep(delay)

        try:
            # if elemente is None, break the loop
            if record is None:
                return
            else:
            # if element is not None process it
                results[record["id"]] = calc(record)
        finally:
            # signal that the task is done
            queue.task_done()
        

def concurrent(delay=0):
    # init queue
    q = queue.Queue(maxsize=RESULT_SIZE/100)

    # init results
    results = [0 for _ in range(RESULT_SIZE)]

    # init cronometer
    start_time = time.perf_counter_ns()
    # create producer and consumer threads
    pThread = threading.Thread(target=producer, args=(q,))
    cThread = threading.Thread(target=consumer, args=(q, results, delay))

    # start both threads
    pThread.start()
    cThread.start()

    # wait for both threads to finish
    pThread.join()
    cThread.join()

    # stop cronometer
    elapsed_time = time.perf_counter_ns() - start_time

    return results, elapsed_time


def plot_put_times(executionTimes):
    plt.plot(put_times)
    plt.title("Put times")
    plt.xlabel("Index")
    plt.ylabel("Time (ns)")
    plt.show()


def metrics(executionTimes):

    print("**************** Metrics ***************")

    for key in executionTimes:
        times = executionTimes[key]

        # median exec time
        median_time = median(times)
        print(f"Median execution time for {key}: {median_time / 1e6} ms")

        # throughput
        #throughput = RESULT_SIZE / (median_time / 1e9)
        #print(f"Throughput for {key}: {throughput} records/s")

    # speedup
    # speedup = median(executionTimes["sequential"]) / median(executionTimes["concurrent"])
    # print(f"Speedup: {speedup}")

    print("*****************************************")


if __name__ == "__main__":

    # run sequential version
    for i in range(REPETITIONS):
        seq_results, seq_time = sequential()
        executionTimes["sequential"][i] = seq_time
        #print(f"Sequential execution time: {seq_time /1e6} ms")
        #print(f"Sequential results: {seq_results}")

    # # run sequential version with delay
    # for i in range(REPETITIONS):
    #     seq_results, seq_time = sequential(delay=0.001)
    #     executionTimes["sequential_with_delay"][i] = seq_time
    #     #print(f"Sequential execution time with delay: {seq_time /1e6} ms")
    #     #print(f"Sequential results: {seq_results}")

    # # run concurrent version
    # for i in range(REPETITIONS):
    #     conc_results, conc_time = concurrent()
    #     executionTimes["concurrent"][i] = conc_time
    #     #print(f"Concurrent execution time: {conc_time /1e6} ms")
    #     #print(f"Concurrent results: {conc_results}")

    # # run concurrent version with delay
    # for i in range(REPETITIONS):
    #     conc_results, conc_time = concurrent(delay=0.001)
    #     executionTimes["concurrent_with_delay"][i] = conc_time
    #     #print(f"Concurrent execution time with delay: {conc_time /1e6} ms")
    #     #print(f"Concurrent results: {conc_results}")

    # print metrics
    metrics(executionTimes)
