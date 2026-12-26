class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for word in strs:
            output += word + "#&é" 
        return output


    def decode(self, s: str) -> List[str]:
        output = s.split("#&é")
        output.pop()
        return output
