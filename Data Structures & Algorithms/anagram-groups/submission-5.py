class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        U:
            I: List of Strings
            O:list of list (any order)
            C:
            E:
        '''

        res = defaultdict(list) #  Makes dict with 'type' as value (Default)
        for s in strs:# update freq array
            count= [0]*26 # 26 chars -> update position by how many chars are in string
            for c in s:
                count[ord(c) - ord('a')] += 1#
            res[tuple(count)].append(s) 

        # tuple makes the key immutable which hashes need to be; key.append(s) 

        return list(res.values())