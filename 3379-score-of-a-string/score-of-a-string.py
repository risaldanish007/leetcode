class Solution(object):
    def scoreOfString(self, s):

      length = len(s)
      i = 1
      total = 0
      
      while i < length:

        if s[i-1] > s[i]:
          total += ord(s[i-1]) - ord(s[i])
          i += 1     
        else:
          total += ord(s[i]) - ord(s[i-1])
          i += 1
      return total
      
s = Solution()