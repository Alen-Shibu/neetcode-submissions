class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for word in strs:
            arr = [0] * 26
            for letter in word:
                arr[ord(letter) - ord('a')]+=1
            tup = tuple(arr)
            if tup in result:
                result[tup].append(word)
            else:
                result[tup] = [word]

        return list(result.values())