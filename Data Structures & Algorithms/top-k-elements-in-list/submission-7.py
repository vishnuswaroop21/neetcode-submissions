from collections import Counter,OrderedDict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts=Counter(nums)
        ord_dict = OrderedDict(sorted(counts.items(),key=lambda items: items[1]))
        res = []
        for i in range(k):
            res.append(ord_dict.popitem()[0])
        return res

