class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        U:
            I: List of Strings
            O:list of list (any order)
            C:
            E:
        '''

        res = defaultdict(list) # Makes dict with 'type' as value

        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c)-ord("a")] +=1 # update freq array
            res[tuple(count)].append(s) # tuple makes the key immutable which hashes need to be; key.append(s) 

        
        return list(res.values())