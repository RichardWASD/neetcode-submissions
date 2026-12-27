class Solution:
    def romanToInt(self, s: str) -> int:
        
        # map the char with the value
        romanDict = {
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" : 1000
        }
        curr_value = 0
        for i in range(len(s)):
            if(i+1 < len(s) and romanDict[s[i]] < romanDict[s[i+1]]): # if the next is larger then subtract the prev total with the next largest
                curr_value -= romanDict[s[i]]
            else: 
                curr_value += romanDict[s[i]]
        return curr_value
