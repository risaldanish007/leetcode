class Solution(object):
    def scoreOfString(self, s):

      length = len(s)
      i = 1
      total = 0
      
      while i < length:
        total += abs(ord(s[i-1]) - ord(s[i]))
        i += 1     
      return total
      
s = Solution()

s.scoreOfString(s="hello")
