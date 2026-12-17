import copy
import queue

# ------------------------- class definition -------------------------

class Process:
    def __init__(self, id, arrival_time, burst_time, priority):
        self.id = id
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.priority = priority

        self.waiting_time = None
        self.completion_time = None

        self.slice_burst_time = None
        self.remaining_burst_time = burst_time

    def __str__(self):
        return (f"<id: {self.id:<4} | "
                f"at: {self.arrival_time!s:<4} | "
                f"bt: {self.burst_time!s:<4} | "
                f"sbt: {self.slice_burst_time!s:<4} | "
                f"rbt: {self.remaining_burst_time!s:<4} | "
                f"p: {self.priority!s:<4} | "
                f"ct: {self.completion_time!s:<4} | "
                f"wt: {self.waiting_time!s:<4}>")


# ------------------------- helper functions -------------------------


# print processes in a gantt chart
def print_processes(processes: list[Process], scheduler: str):

    if scheduler == "fcfs":
        print("\n")
        for process in processes:
            print(
                f"[{"_" * process.burst_time}{process.id} q={process.burst_time}{"_" * process.burst_time}]",
                end=" ")
        print("")

        print(0, end=" ")
        for process in processes:
            print(f"{" " * (process.burst_time * 2 + 6)}{process.completion_time}", end=" ")

        print("\n")

    elif scheduler == "round-robin":
        print("\n")
        for process in processes:
            print(
                f"[{"_" * process.slice_burst_time}{process.id} q={process.slice_burst_time}{"_" * process.slice_burst_time}]",
                end=" ")
        print("")

        print(0, end=" ")
        for process in processes:
            print(f"{" " * (process.slice_burst_time * 2 + 6)}{process.completion_time}", end=" ")

        print("\n")

    else:
        print("invalid input")



# print waiting times prettily
def print_waiting_times(waiting_times: dict):
    print("Waiting times:")
    for process in waiting_times:
        print(f"{process}: {waiting_times[process]} ms")


# print the queue/list of processes (for easy viewing)
def pretty_print(processes):
    if type(processes) == list:
        for i in processes: print(i)

    elif type(processes) == queue.Queue:
        for i in processes.queue: print(i)


# ------------------------- schedulers -------------------------


# first-come first-serve scheduling
def fcfs(processes: list[Process]):
    processes.sort(key=lambda process: process.arrival_time) # sort processes by their arrival time just in case

    # calculate waiting times
    for i in range(len(processes)):
        process: Process = processes[i]

        if i == 0:
            process.completion_time = process.burst_time
            process.waiting_time = 0
        else:
            process.completion_time = processes[i-1].completion_time + process.burst_time
            process.waiting_time = process.completion_time - process.burst_time - process.arrival_time

    # debug process printing
    # pretty_print(processes)


    waiting_times: dict = {}
    for process in processes: waiting_times[process.id] = process.waiting_time

    print_processes(processes, "fcfs")
    print_waiting_times(waiting_times)

    avg_waiting_time = sum(waiting_times.values()) / len(waiting_times)
    print(f"Average waiting time: {avg_waiting_time}")


# round-robin scheduling
def round_robin(processes: list[Process], quantum: int):
    processes.sort(key=lambda process: process.arrival_time) # sort processes by their arrival time just in case

    # enqueue all processes in arrival order
    process_queue = queue.Queue()
    for process in processes: process_queue.put(process)

    completed_processes: list[Process] = []
    while process_queue.qsize() > 0:

        # dequeue the first process in the queue
        process: Process = process_queue.get()

        # if the remaining burst time is more than quantum, have to enqueue another slice
        if process.remaining_burst_time > quantum:

            # for the first process since there are no previous processes to take into account
            if not completed_processes:
                completion_time = quantum
                waiting_time = 0

            # for all other processes
            else:
                completion_time = completed_processes[-1].completion_time + quantum
                waiting_time = completion_time - quantum - process.arrival_time

            # add completed process slice to the list
            completed_process: Process = copy.deepcopy(process)
            completed_process.completion_time = completion_time
            completed_process.waiting_time = waiting_time
            completed_process.slice_burst_time = quantum
            completed_process.remaining_burst_time = completed_process.remaining_burst_time - quantum
            completed_processes.append(completed_process)

            # enqueue remaining slice
            unfinished_process: Process = copy.deepcopy(process)
            unfinished_process.remaining_burst_time = completed_process.remaining_burst_time - quantum
            process_queue.put(unfinished_process)

        # if slice/process can finish in this quantum
        else:

            # for the first process since there are no previous processes to take into account
            if not completed_processes:
                completion_time = process.remaining_burst_time
                waiting_time = 0

            # for all other processes
            else:
                completion_time = completed_processes[-1].completion_time + process.remaining_burst_time
                waiting_time = completion_time - process.burst_time - process.arrival_time

            # add completed process/slice to the list
            completed_process: Process = copy.deepcopy(process)
            completed_process.completion_time = completion_time
            completed_process.waiting_time = waiting_time
            completed_process.remaining_burst_time = None
            completed_process.slice_burst_time = process.remaining_burst_time
            completed_processes.append(completed_process)

    # debugging print of process
    # pretty_print(completed_processes)

    # get waiting times
    waiting_times = {}
    for process in completed_processes:
        waiting_times[process.id] = process.waiting_time

    print_processes(completed_processes, "round-robin")
    print_waiting_times(waiting_times)

    avg_waiting_time = sum(waiting_times.values()) / len(waiting_times)
    print(f"Average waiting time: {avg_waiting_time}")



# ------------------------- demo code -------------------------

# demo_processes = [
#     Process("p1", 0, 8, 3),
#     Process("p2", 1, 5, 1),
#     Process("p3", 2, 7, 2),
#     Process("p4", 3, 3, 5)
# ]
# demo_quantum = 5

# fcfs(demo_processes)
# round_robin(demo_processes, demo_quantum)


# ------------------------- taking input -------------------------

def take_process_input(scheduler):
    print(f"{scheduler:=^80}")
    n_processes: int = int(input("How many processes do you want to input? "))

    processes: list[Process] = []
    for i in range(n_processes):
        print(f"{f" Defining process {i+1} ":-^80}")

        process_id: str = input("What is the process ID? ")
        process_arrival_time: int = int(input("What is the arrival time? "))
        process_burst_time: int = int(input("What is the burst time? "))
        process_priority: int = int(input("What is the priority? "))

        processes.append(Process(process_id, process_arrival_time, process_burst_time, process_priority))

    # pretty_print(processes)
    return processes


def run_fcfs():
    processes: list[Process] = take_process_input(" First-Come First-Serve ")
    fcfs(processes)


def run_round_robin():
    processes: list[Process] = take_process_input(" Round-Robin ")
    quantum: int = int(input("What will be the time quantum?"))
    round_robin(processes, quantum)


print(f"{"":=^80}")
print(f"{" Welcome to CPU Scheduling Simulation ":=^80}")
print(f"{"":=^80}")
print(f"{" Please choose a CPU scheduling algorithm ":^80}")
print(f"{"":^19}{" [f] for First-Come First-Serve ":<61}")
print(f"{"":^19}{" [r] for Round-Robin ":<61}")
print(f"{"":=^80}")

scheduler: str = input("Your input here: ").lower()

if scheduler == "f":
    run_fcfs()

elif scheduler == "r":
    run_round_robin()

else:
    print("invalid input, please try again")
