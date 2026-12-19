class Solution:
    def check(self,s):
        dict={}
        for i in s:
            dict[i]=dict.get(i,0)+1
        return dict
    def isAnagram(self, s: str, t: str) -> bool:
        print(self.check(s))
        print(self.check(t))
        if self.check(s)==self.check(t):
            return True
        return False
        