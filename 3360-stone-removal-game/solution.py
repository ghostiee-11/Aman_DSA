
class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n < 10:
            return False

        n -= 10  # Alice removes 10 stones

        remove = 9
        alice_turn = False

        while n >= remove:
            n -= remove
            remove -= 1
            alice_turn = not alice_turn

        return not alice_turn
