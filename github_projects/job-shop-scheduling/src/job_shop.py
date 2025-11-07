import numpy as np

machines = 3
jobs = [
    [(0,3),(1,2),(2,2)],
    [(0,2),(2,1),(1,4)],
    [(1,4),(2,3)],
    [(2,2),(0,1),(1,3)]
]

def list_schedule(jobs, machines):
    end = [0]*machines
    schedule = []
    for jid, ops in enumerate(jobs):
        time = 0
        for m,d in ops:
            start = max(end[m], time)
            end[m] = start + d
            time = end[m]
            schedule.append((jid, m, start, end[m]))
    return schedule

if __name__ == '__main__':
    s = list_schedule(jobs, machines)
    for e in s:
        print(e)
