class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        hourAngle = (hour % 12) * 30 + minutes * 0.5
        minutesAngle = minutes * 6

        angle = abs(hourAngle - minutesAngle)

        return min(angle, 360-angle)