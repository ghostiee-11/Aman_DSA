class Solution:
    def secondHighest(self, s: str) -> int:
        # taking an empty set, set because, it doesnt store duplicates like 1,2,3,1 stores 1,2,3
        digits = set()

        # loop for filling set with the digits 
        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))

        # sorting digits in descending order 
        digits = sorted(digits, reverse = True)

        # if digits are less than 2 
        if len(digits) < 2 :
            return -1 
        
        # returning digit of index 1 i.e second largest no.
        return digits[1]
        