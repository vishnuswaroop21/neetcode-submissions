class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ops = [0]*len(temperatures)
        n =len(temperatures)
        for i in range (n-2,-1,-1):
            j = i+1
            while j<n and temperatures[j]<=temperatures[i]:
                if ops[j] == 0:
                    j = n
                    break
                j+=ops[j]
            if j <n:
                ops[i] = j - i 

        return ops

            

        