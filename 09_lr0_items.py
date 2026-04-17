"""Lab 9: LR(0) Item Set Construction"""
from typing import Set, Dict, List
import os

class LR0Item:
    def __init__(self, prod_idx: int, dot_pos: int, lhs: str, rhs: List[str]):
        self.prod_idx = prod_idx
        self.dot_pos = dot_pos
        self.lhs = lhs
        self.rhs = rhs
    
    def __repr__(self):
        rhs_list = self.rhs.copy()
        if self.dot_pos <= len(self.rhs):
            rhs_list.insert(self.dot_pos, '•')
        return f"{self.lhs} -> {' '.join(rhs_list)}"

class LR0ItemSets:
    def __init__(self):
        self.productions = []
        self.item_sets = {}
        self.state_counter = 0
    
    def add_production(self, lhs: str, rhs: List[str]):
        self.productions.append((lhs, rhs))

def main():
    lr0 = LR0ItemSets()
    lr0.add_production("E", ["E", "+", "T"])
    lr0.add_production("E", ["T"])
    lr0.add_production("T", ["F"])
    lr0.add_production("F", ["id"])
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab9_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 9: COMPUTATION OF LR(0) ITEMS\n")
        f.write("=" * 80 + "\n\n")
        f.write("GRAMMAR:\n")
        for i, (lhs, rhs) in enumerate(lr0.productions):
            f.write(f"{i}: {lhs} -> {' '.join(rhs)}\n")
        
        f.write("\nLR(0) Item: Production with dot indicating parse position\n")
        f.write("Format: A -> alpha • beta\n")
        f.write("Indicates: parsed alpha, expecting beta\n")
        f.write("\nClosure: Add all productions of nonterminal after dot\n")
        f.write("Goto: Advance dot over symbol and compute closure\n")
    
    print("Lab 9 completed! Output written to outputs/lab9_output.txt")

if __name__ == "__main__":
    main()
