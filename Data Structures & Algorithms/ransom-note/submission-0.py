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

         # Counter for dictionary / Also makes dictionary: 
        countR = Counter(ransomNote)
        countM = Counter(magazine)
    
        for c in countR:
            if(countR[c] > countM[c]):
                return False
        return True
        #Add the chars of each into seperate dicts & count freq

        # for i in range(len(magazine)):
        #     magFreq[magazine[i]] = magFreq.get(magazine[i], 0) + 1

        # for i in range(len(ransomNote)):
        #     ransomFreq[ransomNote[i]] = ransomFreq.get(ransomNote[i], 0) + 1

       
        # How to compare (8 min)