class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        s_map, t_map = {},{}

        for sis in s:
            s_map[sis]=1+s_map.get(sis, 0)
        for tit in t:
            t_map[tit]=1+t_map.get(tit, 0)
        
        return s_map==t_map



        


