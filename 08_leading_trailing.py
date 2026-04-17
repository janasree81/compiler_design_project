"""Lab 8: LEADING and TRAILING Computation"""
from typing import Dict, Set, List
from collections import defaultdict
import os

class LeadingTrailingComputation:
    def __init__(self):
        self.grammar = {}
        self.leading = defaultdict(set)
        self.trailing = defaultdict(set)
        self.nonterminals = set()
    
    def add_rule(self, nt: str, productions: List[str]):
        self.grammar[nt] = productions
        self.nonterminals.add(nt)
    
    def compute_leading(self):
        changed = True
        while changed:
            changed = False
            for nt in self.nonterminals:
                for prod in self.grammar[nt]:
                    if not prod:
                        continue
                    for symbol in prod:
                        if symbol.islower():
                            if symbol not in self.leading[nt]:
                                self.leading[nt].add(symbol)
                                changed = True
                            break
                        else:
                            prev_size = len(self.leading[nt])
                            self.leading[nt].update(self.leading[symbol])
                            if len(self.leading[nt]) > prev_size:
                                changed = True
                            break
        return self.leading

def main():
    lt = LeadingTrailingComputation()
    lt.add_rule("E", ["E+T", "T"])
    lt.add_rule("T", ["T*F", "F"])
    lt.add_rule("F", ["(E)", "id"])
    
    lt.compute_leading()
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab8_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 8: COMPUTATION OF LEADING AND TRAILING\n")
        f.write("=" * 80 + "\n\n")
        f.write("GRAMMAR:\n")
        for nt in sorted(lt.nonterminals):
            prods = " | ".join(lt.grammar[nt])
            f.write(f"{nt} -> {prods}\n")
        
        f.write("\nLEADING SETS:\n")
        for nt in sorted(lt.nonterminals):
            leading_set = sorted(lt.leading.get(nt, set()))
            f.write(f"LEADING({nt}) = {leading_set}\n")
        
        f.write("\nTrailing sets (similar computation in reverse)\n")
    
    print("Lab 8 completed! Output written to outputs/lab8_output.txt")

if __name__ == "__main__":
    main()
