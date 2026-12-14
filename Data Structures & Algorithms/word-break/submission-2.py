class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        failed = set()
        
        def search(s: str) -> bool:
            # Base case: we matched the full string
            if not s:
                return True

            # Check if we already matched s
            if s in failed:
                return False
            # if s in memo:
            #     return True

            # Try each word
            for w in wordDict:
                if s.startswith(w):
                    # Search the rest of the word. On success, add s to memo.
                    matched = search(s[len(w):])
                    if matched:
                        return True
                    else:
                        failed.add(s)
                    
            return False

        return search(s)