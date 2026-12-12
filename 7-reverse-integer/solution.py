class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x <0 else 1 

        x = abs(x)
        rev = str(x)[::-1]

        limit = "2147483648" if sign < 0 else "2147483647"

        if len(rev)>10 :
            return 0 
        
        if len(rev) == 10 and rev > limit :
            return 0 

        rev = int(rev) * sign 
        return rev