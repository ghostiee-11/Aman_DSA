class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
        
        if not s:
            return True 

        for shift in range(len(s)):
            rotated: str = s[shift:] + s[:shift]

            if rotated == goal:
                return True
        
        return False
        