"""Lab 10: Postfix and Prefix Expression Conversion"""
import os

class ExpressionConverter:
    def __init__(self):
        self.precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        self.infix_expr = ""
        self.postfix_expr = ""
        self.prefix_expr = ""
    
    def infix_to_postfix(self, infix: str) -> str:
        """Convert infix to postfix using stack"""
        stack = []
        result = ""
        
        for char in infix:
            if char.isalnum():
                result += char
            elif char == '(':
                stack.append(char)
            elif char == ')':
                while stack and stack[-1] != '(':
                    result += stack.pop()
                stack.pop()
            elif char in self.precedence:
                while (stack and stack[-1] != '(' and 
                       stack[-1] in self.precedence and
                       self.precedence[stack[-1]] >= self.precedence[char]):
                    result += stack.pop()
                stack.append(char)
        
        while stack:
            result += stack.pop()
        
        return result
    
    def infix_to_prefix(self, infix: str) -> str:
        """Convert infix to prefix by reversing and using postfix logic"""
        reversed_infix = infix[::-1]
        for i, char in enumerate(reversed_infix):
            if char == '(':
                reversed_infix = reversed_infix[:i] + ')' + reversed_infix[i+1:]
            elif char == ')':
                reversed_infix = reversed_infix[:i] + '(' + reversed_infix[i+1:]
        
        postfix = self.infix_to_postfix(reversed_infix)
        return postfix[::-1]
    
    def postfix_to_infix(self, postfix: str) -> str:
        """Convert postfix to infix"""
        stack = []
        for char in postfix:
            if char.isalnum():
                stack.append(char)
            elif char in self.precedence:
                b = stack.pop()
                a = stack.pop()
                stack.append(f"({a}{char}{b})")
        
        return stack[0] if stack else ""

def main():
    converter = ExpressionConverter()
    
    test_exprs = [
        "a+b*c",
        "(a+b)*c",
        "((a+b)*c-d)/e"
    ]
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab10_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 10: POSTFIX AND PREFIX EXPRESSION CONVERSION\n")
        f.write("=" * 80 + "\n\n")
        
        for expr in test_exprs:
            postfix = converter.infix_to_postfix(expr)
            prefix = converter.infix_to_prefix(expr)
            
            f.write(f"Infix:   {expr}\n")
            f.write(f"Postfix: {postfix}\n")
            f.write(f"Prefix:  {prefix}\n")
            f.write("\n")
        
        f.write("CONVERSION ALGORITHMS:\n")
        f.write("Infix to Postfix: Use stack with operator precedence\n")
        f.write("Infix to Prefix: Reverse infix, convert to postfix, reverse result\n")
    
    print("Lab 10 completed! Output written to outputs/lab10_output.txt")

if __name__ == "__main__":
    main()
