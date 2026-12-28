class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        '''
        U: Does the mag have write char + Freq to make ransom note
            I: 2 strings
            O: Bool
            C:
            E:
        '''
        if(len(magazine) < len(ransomNote)): # quick checker
            return False

        magFreq = {} # create the empty dicts
        ransomFreq = {}
         # Counter for dictionary / Also makes dictionary: 
        # countR = Counter(ransomNote)
        # countM = Counter(magazine)
    
        # for c in countR:
        #     if(countR[c] > countM[c]):
        #         return False
        # return True
        #Add the chars of each into seperate dicts & count freq

        for i in range(len(magazine)):
            magFreq[magazine[i]] = magFreq.get(magazine[i], 0) + 1

        for i in range(len(ransomNote)):
            ransomFreq[ransomNote[i]] = ransomFreq.get(ransomNote[i], 0) + 1
        
        for c in ransomFreq:
            if(ransomFreq[c]> magFreq.get(c,0)):
                return False
        return True

       
        # How to compare (8 min)