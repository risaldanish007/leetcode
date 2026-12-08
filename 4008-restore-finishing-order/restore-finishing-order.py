class Solution(object):
    def recoverOrder(self, order, friends):
      friends = set(friends)
      res = []
      for i in order:
        if i in friends:
            res.append(i)
      return res
        