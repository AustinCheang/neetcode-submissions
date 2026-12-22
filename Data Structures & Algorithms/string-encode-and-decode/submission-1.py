class Solution:
    # Time: O(n) | Space: O(n)
    def encode(self, strs: List[str]) -> str:
        result = []

        for word in strs:
            result.append(str(len(word)) + "#" + word)

        return "".join(result)


    # Time: O(n) | Space: O(n)
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1

            length = int(s[i:j])
            start = j + 1
            end = start + length

            result.append(s[start:end])

            i = end

        return result
