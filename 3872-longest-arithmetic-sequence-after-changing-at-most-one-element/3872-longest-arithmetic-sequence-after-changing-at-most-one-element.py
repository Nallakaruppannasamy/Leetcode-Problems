class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        size = len(nums)
        if size <= 2:
            return size

        pref = [2] * size
        pref[0] = 1
        for idx in range(2, size):
            if nums[idx] - nums[idx - 1] == nums[idx - 1] - nums[idx - 2]:
                pref[idx] = pref[idx - 1] + 1

        suff = [2] * size
        suff[-1] = 1
        for idx in range(size - 3, -1, -1):
            if nums[idx + 1] - nums[idx] == nums[idx + 2] - nums[idx + 1]:
                suff[idx] = suff[idx + 1] + 1

        best = max(suff[1] + 1, pref[size - 2] + 1)

        for idx in range(1, size - 1):
            prev_i, next_i = idx - 1, idx + 1
            best = max(best, pref[prev_i] + 1, suff[next_i] + 1)

            span = nums[next_i] - nums[prev_i]
            if span % 2 == 0:
                step = span // 2
                merged = 3
                if prev_i > 0 and (nums[prev_i] - nums[prev_i - 1]) == step:
                    merged += pref[prev_i] - 1
                if next_i < size - 1 and (nums[next_i + 1] - nums[next_i]) == step:
                    merged += suff[next_i] - 1
                best = max(best, merged)

        return best
