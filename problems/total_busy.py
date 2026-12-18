def total_busy(meetings:list[list[int]]) -> int:
    if not meetings: return 0
    meetings.sort(key=lambda x: x[0])
    merged_meetings = []
    for start, end in meetings:
        if merged_meetings and start <= merged_meetings[-1][1]:
            merged_meetings[-1][1] = max(end, merged_meetings[-1][1])
            continue
        merged_meetings.append([start, end])
    return sum([end - start for start, end in merged_meetings])

print(total_busy([[9, 11], [10, 12], [14, 15]])) # 4
print(total_busy([[1, 3], [3, 5]])) # 4
print(total_busy([[8, 10], [8, 10], [9, 9]])) # 2
print(total_busy([])) # 0