class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # Check hand is divisible by groupSize
        if len(hand) % groupSize != 0:
            return False

        # Count number of each card
        counts = defaultdict(int)
        for h in hand:
            counts[h] += 1

        # Build each group
        groups_needed = len(hand) // groupSize

        for _ in range(groups_needed):
            # Start at the minimum available card
            start_card = min(counts.keys())

            # Check that each card in the group is available
            for i in range(start_card, start_card + groupSize):
                if counts[i] == 0:
                    return False
                # Decrement the card count
                counts[i] -= 1
                if counts[i] == 0:
                    counts.pop(i)

        return True
        