class Solution(object):
    def twoSum(self, numbers, target):
        seen={}
        for i,x in enumerate(numbers):
            complement=target-x
            if complement in seen:
                return[seen[complement]+1,i+1]
            seen[x]=i
        return[]


        
        
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        