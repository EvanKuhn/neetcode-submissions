class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n < 2:
            return s
        longest = ""

        # Check 
        for even in [False, True]:
            for m in range(n):  # Index of middle char
                for l in range(n):  # Length to grow left + right
                    i = m - l                  # Left index
                    j = m + l + int(even) + 1  # Right, 1 past end
                    
                    # Stop if indexes are invalid
                    if i < 0 or j > n:
                        break

                    # Get substr and check if palindrome
                    substr = s[i:j]

                    # Check palindrome
                    if s[i] != s[j-1]:
                        break

                    # Update longest palindrome
                    if len(substr) > len(longest):
                        longest = substr
        
        return longest