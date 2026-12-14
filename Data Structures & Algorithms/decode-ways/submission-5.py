class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}

        def ways(s: str) -> int:
            n = len(s)
            if s == "0":
                return 0
            if n < 2:
                return 1
            c = int(s[0])

            # There's no way to decode '0'
            if c == 0:
                return 0

            # Check cache
            if s in memo:
                return memo[s]

            # For '1', we can take either the first 1 or two chars
            if c == 1:
                memo[s] = ways(s[1:]) + ways(s[2:])

            # Handle '2': we can only take two chars if the
            # second char is 0-6 (i.e. 20-26)
            elif c == 2:
                if int(s[1]) < 7:
                    memo[s] = ways(s[1:]) + ways(s[2:])
                else:
                    memo[s] = ways(s[1:])

            # For '3', we don't branch, so just return the number
            # of ways to decode the rest of the string
            elif c >= 3:
                memo[s] = ways(s[1:])

            return memo[s]

        return ways(s)
            
            
            