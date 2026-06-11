#!/usr/bin/env python3

def check_intersection(interval, intervals):
    new_interval=[]
    for i in range(len(intervals)):
        if (interval != intervals[i]) and (interval[0] <= intervals[i][0] <= interval[1]):
            new_interval.append(interval[0])
            if interval[1] < intervals[i][1]:
                new_interval.append(intervals[i][1])
            else:
                new_interval.append(interval[1])
            intervals.remove(intervals[i])
            intervals.remove(interval)
            intervals.append(new_interval)
            break
    return intervals

def sum_of_intervals(intervals):
    print(f"\nSource intervals: {intervals}")
    while True:
        intervals = sorted(intervals, key=lambda interval: interval[0])
        new_intervals = check_intersection(intervals[0], intervals.copy())
        if new_intervals != intervals:
            intervals = new_intervals
        else:
            break
    print(f"Target intervals:{new_intervals}")
    sum = 0
    for i in range(len(intervals)):
        sum += intervals[i][1] - intervals[i][0]
    print(f"Sum of instervals: {sum}")


l1 = [ [1, 4], [7, 10], [3, 5] ]
l2 = [ [1, 2], [6, 10], [11, 15] ]
l3 = [ [1, 5], [10, 20], [1, 6], [16, 19], [5, 11] ]
l4 = [ [-100000000, 10], [0, 20], [30, 40] ]
l5 = [ [0, 20], [-100000000, 10], [30, 40] ]

sum_of_intervals(l1)
sum_of_intervals(l2)
sum_of_intervals(l3)
sum_of_intervals(l4)
sum_of_intervals(l5)