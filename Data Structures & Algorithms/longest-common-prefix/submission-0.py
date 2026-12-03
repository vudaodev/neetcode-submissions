'''
- keep track of common prefix chars (res) -> array that we'll change to string
- Sort to find shortest string -> O(n) where n = num of strings
Loop through
- Loop through all of the characters in shortest string 1 by 1.
    - For each character, check whether the other words have the same character at that index. -> if not, return common prefix chars
    - If all words have that char, add char to res

'''
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = []
        strs_sorted = sorted(strs, key = lambda x: len(x))
        shortest_str = strs_sorted[0]
        for i,char in enumerate(shortest_str):
            for string in strs:
                if string[i] != char:
                    return "".join(res)
            res.append(char)
        return "".join(res)
