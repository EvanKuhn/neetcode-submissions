class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # Determine the 'net' cost at each index. This is the amount of gas
        # at that station, minus the cost to go to the next station.
        n = len(gas)
        net = [gas[i] - cost[i] for i in range(n)]
        if sum(net) < 0:
            return -1
        
        # print(gas)
        # print(cost)
        # print(net)

        start = 0
        d = 0
        tank = 0

        while d < n:
            # Calculate gas tank after this station
            i = (start + d) % n
            tank += net[i]

            # If tank is below empty, reset to next index
            if tank < 0:
                start = (i + 1) % n
                d = 0
                tank = 0
            else:
                d += 1

        return start
