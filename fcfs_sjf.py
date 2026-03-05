# CPU Scheduling Simulator - FCFS & SJF
# Sana Version for SURE 2026 Application

def fcfs(processes):
    processes.sort(key=lambda x: x[1])  # sort by arrival time
    current_time = 0
    total_wt = 0
    total_tat = 0
    print("\nFCFS Scheduling:")
    print("Process | Waiting Time | Turnaround Time")
    for p in processes:
        pid, arrival, burst = p
        if current_time < arrival:
            current_time = arrival
        waiting_time = current_time - arrival
        completion_time = current_time + burst
        turnaround_time = completion_time - arrival
        total_wt += waiting_time
        total_tat += turnaround_time
        current_time = completion_time
        print(f"P{pid}\t   {waiting_time}\t\t   {turnaround_time}")
    print("Average Waiting Time:", round(total_wt / len(processes), 2))
    print("Average Turnaround Time:", round(total_tat / len(processes), 2))

def sjf(processes):
    processes = sorted(processes, key=lambda x: (x[1], x[2]))  # sort by arrival, then burst
    n = len(processes)
    completed = 0
    current_time = 0
    is_completed = [False]*n
    wt = [0]*n
    tat = [0]*n

    print("\nSJF Scheduling (Non-preemptive):")
    print("Process | Waiting Time | Turnaround Time")

    while completed != n:
        idx = -1
        min_bt = float('inf')
        for i in range(n):
            pid, arrival, burst = processes[i]
            if arrival <= current_time and not is_completed[i]:
                if burst < min_bt:
                    min_bt = burst
                    idx = i
                elif burst == min_bt:
                    if arrival < processes[idx][1]:
                        idx = i
        if idx != -1:
            pid, arrival, burst = processes[idx]
            waiting_time = current_time - arrival
            turnaround_time = waiting_time + burst
            wt[idx] = waiting_time
            tat[idx] = turnaround_time
            current_time += burst
            is_completed[idx] = True
            completed += 1
            print(f"P{pid}\t   {waiting_time}\t\t   {turnaround_time}")
        else:
            current_time += 1  # idle CPU

    print("Average Waiting Time:", round(sum(wt)/n,2))
    print("Average Turnaround Time:", round(sum(tat)/n,2))

# Main Program

print("CPU Scheduling Simulator - FCFS & SJF")
n = int(input("Enter number of processes: "))
processes = []

for i in range(n):
    arrival = int(input(f"Enter arrival time for P{i+1}: "))
    burst = int(input(f"Enter burst time for P{i+1}: "))
    processes.append((i+1, arrival, burst))

fcfs(processes.copy())
sjf(processes.copy())