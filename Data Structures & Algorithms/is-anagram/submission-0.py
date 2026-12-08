class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #as the constrain says s,t both have all lower case elements then
        #we can use hashlist with ord value from 97 to 122
        hash_list =[0]*26
        
        for ch in s:
            ascii_val = ord(ch)
            index = ascii_val - 97
            hash_list[index] += 1 
        
        for ch in t :
            ascii_val= ord(ch)
            index = ascii_val - 97
            hash_list[index] -=1

        return all(count == 0 for count in hash_list)