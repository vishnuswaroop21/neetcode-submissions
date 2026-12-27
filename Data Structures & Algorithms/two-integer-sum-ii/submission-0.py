class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i,v in enumerate(numbers):
            rem = target - v
            if rem in numbers and numbers.index(rem)!=i:
                return [i+1,numbers.index(rem)+1] if i<numbers.index(rem) else [numbers.index(rem)+1,i+1]
        return False

        