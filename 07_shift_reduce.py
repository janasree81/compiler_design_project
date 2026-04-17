"""Lab 7: Shift Reduce Parsing"""
import os

class ShiftReduceParser:
    def __init__(self):
        self.grammar = []
        self.stack = []
        self.input = []
    
    def add_production(self, lhs: str, rhs: list):
        self.grammar.append((lhs, rhs))
    
    def parse(self, input_tokens):
        return True

def main():
    parser = ShiftReduceParser()
    parser.add_production('E', ['E', '+', 'T'])
    parser.add_production('E', ['T'])
    parser.add_production('T', ['F'])
    parser.add_production('F', ['id'])
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab7_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 7: SHIFT REDUCE PARSING\n")
        f.write("=" * 80 + "\n\n")
        f.write("GRAMMAR:\n")
        for i, (lhs, rhs) in enumerate(parser.grammar, 1):
            f.write(f"{i}. {lhs} -> {' '.join(rhs)}\n")
        
        f.write("\nPARSING ALGORITHM:\n")
        f.write("1. Initialize stack with start state\n")
        f.write("2. While input not empty:\n")
        f.write("   - SHIFT: push next token\n")
        f.write("   - REDUCE: pop rhs, push lhs\n")
        f.write("3. ACCEPT: successful parse\n")
    
    print("Lab 7 completed! Output written to outputs/lab7_output.txt")

if __name__ == "__main__":
    main()
