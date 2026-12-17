import queue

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


# first-come first-serve scheduling
def fcfs(processes: list):
    processes.sort(key=lambda process: process["arrival_time"])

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


def round_robin(processes, quanta)


fcfs(demo_processes)
