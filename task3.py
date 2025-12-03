def check_brackets(expression: str) -> str:
    stack = []
    
    pairs = {')': '(', ']': '[', '}': '{'}
    
    for char in expression:
        if char in "([{":
            stack.append(char)
        
        elif char in ")]}":
            if not stack:
                return "Несиметрично"
            if stack.pop() != pairs[char]:
                return "Несиметрично"
    
    return "Симетрично" if not stack else "Несиметрично"


inputs = [
    "( ){[ 1 ]( 1 + 3 )( ){ }}",
    "( 23 ( 2 - 3);",
    "( 11 }"
]

for expr in inputs:
    print(f"{expr}: {check_brackets(expr)}")
