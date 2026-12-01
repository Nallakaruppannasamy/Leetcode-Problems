
class Solution:
    def avoidFlood(self, rains: List[int]) -> List[int]:
        ans = [1] * len(rains)
        last_rain = {}
        dry_days = []

        for i, lake in enumerate(rains):

            if lake == 0:
                dry_days.append(i)
                continue

            ans[i] = -1

            if lake in last_rain:
                left = 0
                right = len(dry_days) - 1
                pos = -1

                while left <= right:
                    mid = (left + right) // 2

                    if dry_days[mid] > last_rain[lake]:
                        pos = mid
                        right = mid - 1
                    else:
                        left = mid + 1

                if pos == -1:
                    return []

                day = dry_days.pop(pos)
                ans[day] = lake

            last_rain[lake] = i

        return ans
