class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        lookup = {"}":"{", "]":"[", ")":"("}

        for tag in s: 

            if tag in lookup.values(): 
                stack.append(tag)

            elif tag in lookup.keys(): 
                if not stack or stack.pop() != lookup[tag]: 
                    return False

        return not stack