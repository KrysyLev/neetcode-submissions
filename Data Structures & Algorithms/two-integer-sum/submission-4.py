class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # init a hash map
        hmap = {}

        # # Add nums into hmap
        # for i, num in enumerate(nums):
        #     hmap[num] = i

        # Calculate the need number
        for i in range (len(nums)):
            need = target - nums[i]
            # Check if the need in the hmap
            if need in hmap:
                return[hmap[need], i]
            hmap[nums[i]] = i
        return []