class Solution:
    def dominantIndex(self, nums):

        largest = nums[0]
        index = 0

        for i in range(len(nums)):
            if nums[i] > largest:
                largest = nums[i]
                index = i

        for num in nums:
            if num != largest:
                if largest < 2 * num:
                    return -1

        return index
