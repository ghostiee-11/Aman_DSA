class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t) :
            return False

        forward: dict [str, str] = {}
        reverse: dict [str, str] = {}

        for source, target in zip(s,t):
            if source in forward and forward[source] != target:
                return False

            if target in reverse and reverse[target] != source:
                return False

            forward[source] = target 
            reverse[target] = source

        return True
