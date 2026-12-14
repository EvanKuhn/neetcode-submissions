class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Edge cases
        if amount == 0:
            return 0
        if min(coins) > amount:
            return -1

        # Remove any coins greater than the amount
        coins = [c for c in coins if c <= amount]
        print(coins)

        # Ensure coins are sorted least to greatest
        coins.sort()

        # Build answers here
        length = max(amount, max(coins)) + 1
        answers = [None] * length

        # Initialize answers for single coins
        for c in coins:
            answers[c] = [c]

        # Solve for each amount above the smallest coin
        for a in range(min(coins)+1, amount+1):
            # Skip optimal solutions (length=1)
            if answers[a] is not None and len(answers[a]) == 1:
                continue
            
            # Try each coin
            for c in coins:
                remaining = a - c
                # Keep looping. Larger coins will be last and
                # should produce smaller answers.
                if remaining > 0 and answers[remaining]:
                    candidate = answers[remaining] + [c]
                    if answers[a] is None or len(candidate) < len(answers[a]):
                        answers[a] = candidate
                #print(f"{a}: {answers[a]}")

        #print(answers)
        a = answers[amount]
        return -1 if a is None else len(a)
                


