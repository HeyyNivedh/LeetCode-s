class Solution:
    def frequencySort(self, s: str) -> str:
        freq={}
        for ch in s:
            if ch in freq:
                freq[ch]+=1
            else:
                freq[ch]=1
        characters=sorted(freq,key=freq.get,reverse=True)
        result=""
        for ch in characters:
            result += ch*freq[ch]
        return result