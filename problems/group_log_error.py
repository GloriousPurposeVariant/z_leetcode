from collections import defaultdict


def count_levels(logs: list[str]) -> dict:
    counter = defaultdict(int)
    for log in logs:
        _, _, level, _ = log.split(" ", 3)
        counter[level] += 1
    return dict(counter)

def top_message(logs: list[str], log_level: str) -> str:
    counter = defaultdict(int)
    top_message = ""
    for log in logs:
        _, _, level, message = log.split(" ", 3)
        if level == log_level:
            counter[message] += 1
            top_message = top_message if top_message in counter and counter[top_message] >= counter[message] else message
    return top_message


logs = [
  "2026-12-03 10:15:02 ERROR payment timeout",
  "2026-12-03 10:15:05 INFO user login",
  "2026-12-03 10:16:00 ERROR db connection lost",
  "2026-12-03 10:17:30 ERROR payment timeout",
  "2026-12-03 10:18:00 WARN slow query",
]

print(count_levels(logs)) # {"ERROR": 3, "INFO": 1, "WARN": 1}
print(top_message(logs, "ERROR")) # "payment timeout"
print(top_message(logs, "DEBUG")) # ""
print(top_message(logs, "INFO")) # "user login"