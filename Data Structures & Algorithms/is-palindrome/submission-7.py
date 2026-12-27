class Solution:
    def isPalindrome(self, s: str) -> bool:
        st= ''.join([ i.lower() for i in s if i.isalnum()])
        return True if st ==st[::-1] else False

        