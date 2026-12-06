class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        m = defaultdict(int)
        for i in range(len(numbers)):
            need = target - numbers[i]
            if m[need]:
                return[m[need], i + 1]
            m[numbers[i]] = i + 1
        return []