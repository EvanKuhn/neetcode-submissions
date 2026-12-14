class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        if n < 2:
            return 1
        count = 0

        # Check 
        for even in [False, True]:
            for m in range(n):  # Index of middle char
                for l in range(n):  # Length to grow left + right
                    i = m - l                  # Left index
                    j = m + l + int(even) + 1  # Right, 1 past end
                    
                    # Stop if indexes are invalid
                    if i < 0 or j > n:
                        break

                    # Get substr, stop if not palindrome
                    substr = s[i:j]
                    if s[i] != s[j-1]:
                        break
                    

                    # Update count
                    count += 1
        
        return count