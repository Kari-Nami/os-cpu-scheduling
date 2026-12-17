import queue
from os import MFD_ALLOW_SEALING

demo_processes = [
    {
        "id": "p1",
        "arrival_time": 0,
        "burst_time": 8,
        "priority": 3,
    },
    {
        "id": "p2",
        "arrival_time": 1,
        "burst_time": 5,
        "priority": 1,
    },
    {
        "id": "p3",
        "arrival_time": 2,
        "burst_time": 7,
        "priority": 2,
    },
    {
        "id": "p4",
        "arrival_time": 3,
        "burst_time": 3,
        "priority": 5,
    }
]


# print processes in a gantt chart
def print_processes(processes_ordered):
    print("\n")
    for process in processes_ordered:
        print(f"[{"_" * process["burst_time"]}{process["id"]} q={process["burst_time"]}{"_" * process["burst_time"]}]", end=" ")
    print("\n")


# print the queue/list of processes (for easy viewing)
def pretty_print(processes):
    if type(processes) == list:
        for i in processes: print(i)

    elif type(processes) == queue.Queue:
        for i in processes.queue: print(i)


def find_latest_arrival_time(processes):
    latest_arrival_time = -1
    for process in processes.queue:
        latest_arrival_time = max(latest_arrival_time, process["arrival_time"])

    return latest_arrival_time


# first-come first-serve scheduling
def fcfs(processes: list):
    processes.sort(key=lambda process: process["arrival_time"]) # sort processes by their arrival time just in case

    pretty_print(processes)

    # calculate waiting times
    for i in range(len(processes)):
        process = processes[i]

        if i == 0:
            process["completion_time"] = process["burst_time"]
            process["waiting_time"] = 0
        else:
            process["completion_time"] = processes[i-1]["completion_time"] + process["burst_time"]
            process["waiting_time"] = process["completion_time"] - process["burst_time"] - process["arrival_time"]

    print_processes(processes)
    pretty_print(processes)


def round_robin(processes, quantum):
    processes.sort(key=lambda process: process["arrival_time"]) # sort processes by their arrival time just in case

    process_queue = queue.Queue()
    for process in processes: process_queue.put(process)

    # pretty_print(process_queue)

    all_processes_done = False
    completed_processes = []
    while not all_processes_done:

        if process_queue.qsize() > 0:
            process = process_queue.get() # dequeue the first process in the queue
            print(process)
        else:
            all_processes_done = True
            break

        # if the remaining burst time is more than quantum, have to enqueue another slice
        if process["burst_time"] > quantum:
            remaining_time = process["burst_time"] - quantum

            # for the first process since there are no previous processes to take into account
            if not completed_processes:
                completion_time = quantum
                waiting_time = 0

            # for all other processes
            else:
                completion_time = completed_processes[-1]["completion_time"] + quantum
                waiting_time = completion_time - quantum - process["arrival_time"]

            completed_processes.append({
                "id": process["id"],
                "arrival_time": process["arrival_time"],
                "slice_burst_time": quantum,
                "burst_time": process["burst_time"],
                "priority": process["priority"],
                "completion_time": completion_time,
                "waiting_time": waiting_time
            })

            process_queue.put({
                "id": process["id"],
                "arrival_time": process["arrival_time"],
                "slice_burst_time": remaining_time,
                "burst_time": process["burst_time"],
                "priority": process["priority"]
            })

        # if slice/process can finish in this quantum
        else:
            burst_time = process.get("slice_burst_time", "burst_time")
            print(burst_time)

            if not completed_processes:
                completion_time = burst_time
                waiting_time = 0
            else:
                completion_time = completed_processes[-1]["completion_time"] + burst_time
                waiting_time = completion_time - process["burst_time"] - process["arrival_time"]

            completed_processes.append({
                "id": process["id"],
                "arrival_time": process["arrival_time"],
                "slice_burst_time": burst_time,
                "burst_time": process["burst_time"],
                "priority": process["priority"],
                "completion_time": completion_time,
                "waiting_time": waiting_time
            })

    pretty_print(completed_processes)

    # get waiting times
    waiting_times = {}
    for process in completed_processes:
        waiting_times[process["id"]] = process["waiting_time"]

    print(waiting_times)
    print_processes(completed_processes)



# fcfs(demo_processes)
demo_quantum = 5
round_robin(demo_processes, demo_quantum)