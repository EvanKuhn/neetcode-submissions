class Solution:
    def is_palindrome(self, s: str) -> str:
        n = len(s)
        even = n % 2 == 0
        if n < 2:
            return True
        
        m = (n // 2) - int(even)
        i = m
        j = m + int(even)

        while i >= 0 and j < n:
            if s[i] != s[j]:
                return False
            i -= 1
            j += 1
        return True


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
                    # if n - m < len(longest) / 2:
                    #     break
                    # Get substr and check if palindrome
                    substr = s[i:j]
                    #print(f"{i},{j}: {substr}")
                    #if not self.is_palindrome(substr):
                    # Check palindrome
                    if s[i] != s[j-1]:
                        break
                    # Update longest palindrome
                    if len(substr) > len(longest):
                        #print(f"- recording {substr}")
                        longest = substr
        
        return longest