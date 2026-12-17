class Solution(object):
    def isValid(self, s):
        stack = []
        bracket_map = { ')':'(', ']':'[', '}':'{'}
        for char in s:
            if char in bracket_map:
                top_ele = stack.pop() if stack else '#'
                if bracket_map[char] != top_ele:
                    return False
            elif char in bracket_map.values():
                    stack.append(char)
            else:
                return False
        return not stack

        