import queue

demo_processes = {
    "p1": {
        "arrival_time": 0,
        "burst_time": 8,
        "priority": 3
    },
    "p2": {
        "arrival_time": 1,
        "burst_time": 5,
        "priority": 1
    },
    "p3": {
        "arrival_time": 2,
        "burst_time": 7,
        "priority": 2
    },
    "p4": {
        "arrival_time": 3,
        "burst_time": 3,
        "priority": 5
    },
}

print(demo_processes["p1"]["burst_time"])

def print_processes(processes_ordered):
    for name, process in processes_ordered.items():
        print(f"[{"_" * process["burst_time"]}{name} q={process["burst_time"]}{"_" * process["burst_time"]}]", end=" ")


def pretty_print(processes):
    for i in processes.queue:
        name, process = next(iter(i.items()))
        print(f"{name}: {process}")


def fcfs(processes: dict):
    waiting_processes = queue.Queue()

    for name, process in processes.items():
        waiting_processes.put({name: process})

    pretty_print(waiting_processes)
    print_processes(processes)




fcfs(demo_processes)
