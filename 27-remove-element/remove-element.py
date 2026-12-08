class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        write = 0
        i = 0

        while i < len(nums):
            if nums[i] != val:
                nums[write] = nums[i]
                write += 1

            i += 1

        return write