class Solution:

    def encode(self, strs: List[str]) -> str:
        str_len,nums_str = [],len(strs)
        res = str(nums_str) + ':'

        for s in strs:
            str_len.append(str(len(s)))
        str_nums = ','.join(str_len)
        str_ls = ''.join(strs)
        print(res + str_nums +':'+ str_ls)
        return res + str_nums +':'+ str_ls
       


            


    def decode(self, s: str) -> List[str]:
        if s == '0::':
            return []
        index = s.index(':')
        s1 = s[index+1::]
        index = s1.index(':')
        print(s1[:index:])
        s_len = [ int(i)  for i in s1[:index:].split(',') ]
        s_vals = s1[index+1::]
        offset = 0
        res = []
        for le in s_len:
            l = offset 
            r = l + le
            res.append(s_vals[l:r:])
            offset+= le
        return res



 