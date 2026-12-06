class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # Copy to A to save original index
        A = []

        # loop enumerate inside
        for i, num in enumerate(nums):
            A.append([num, i])
        
        # Sort the array
        A.sort()

        #initialize 2 pointer
        i, j = 0, len(nums) - 1

        #Loop inside the array until success
        while i < j:
            cur = A[i][0] + A[j][0]
            if cur == target:
                return [min(A[i][1], A[j][1]),
                        max(A[i][1], A[j][1])]
            elif cur < target:
                i += 1
            else:
                j -= 1
        return []       