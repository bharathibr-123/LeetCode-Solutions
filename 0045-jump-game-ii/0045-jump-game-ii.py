class Solution:
    def jump(self, nums: list[int]) -> int:
        m = 0
        end = 0
        count = 0

        for i in range(len(nums)-1):
            m = max(m, i + nums[i])

            if i == end:
                count += 1
                end = m

        return count