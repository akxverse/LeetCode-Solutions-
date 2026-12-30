class Solution(object):
    def kthDistinct(self, arr, k):
        distinct =[]
        for i in arr:
            if arr.count(i) ==1:
                distinct.append(i)
            if len(distinct) == k:
                return i
        return ""

        