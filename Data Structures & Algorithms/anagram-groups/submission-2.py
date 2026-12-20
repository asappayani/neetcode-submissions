"""
solution: iterate through str list. for each string, we'll have an array of size 26, representing the
alphabet. we iterate through the string and increment the corresponding index in the array for that letter.
the final array will be a key in a hashmap. each key will be paired with another array containing
all the anagrams that contain the exact same characters and number of characters as the key. we'll return a list of all the values in the hashmap
"""

from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram_map = defaultdict(list)

        for word in strs:
            chars = [0] * 26

            for character in word:
                chars[ord(character) - ord('a')] += 1
            
            anagram_map[tuple(chars)].append(word)

        return list(anagram_map.values())
