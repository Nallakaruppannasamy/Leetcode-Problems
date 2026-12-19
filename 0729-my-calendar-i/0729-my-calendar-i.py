from bisect import bisect_right

class MyCalendar:
    def __init__(self):
        self.events = []

    def book(self, startTime: int, endTime: int) -> bool:
        idx = bisect_right(self.events, (startTime, endTime))
        if (idx > 0 and self.events[idx - 1][1] > startTime) or (
            idx < len(self.events) and self.events[idx][0] < endTime
        ):
            return False

        self.events.insert(idx, (startTime, endTime))
        return True