class Solution:
    def minOperations(self, nums: List[int]) -> int:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        operations = 0

        for freq in count.values():
            if freq == 1:
                return -1

            operations += freq // 3

            if freq % 3 != 0:
                operations += 1

        return operations