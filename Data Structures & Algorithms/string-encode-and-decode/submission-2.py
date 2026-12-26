class Solution:

    def encode(self, strs: List[str]) -> str:
        encoder = []

        for i in range(len(strs)):
            encoder.append((str(len(strs[i]))+'#'+ strs[i]))

        return ''.join(encoder)

    def decode(self, s: str) -> List[str]:
        decoder = []
        i = 0
        while i< len(s):

            j = i

            while s[j]!='#':
                j +=1 
            num = int(s[i:j])

            decoder.append(s[j+1: j+1+num])
            i = j+1+ num

        return decoder