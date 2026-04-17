"""Lab 6: Predictive Parsing Table (LL(1) Parsing)"""
from typing import Dict, Set, List
from collections import defaultdict
import os

class PredictiveParsingTable:
    def __init__(self):
        self.grammar = {}
        self.first = defaultdict(set)
        self.follow = defaultdict(set)
        self.M = {}
        self.nonterminals = set()
    
    def add_rule(self, nt: str, productions: List[str]):
        self.grammar[nt] = productions
        self.nonterminals.add(nt)
    
    def compute_first(self):
        changed = True
        while changed:
            changed = False
            for nt, prods in self.grammar.items():
                for prod in prods:
                    if not prod or prod == 'ε':
                        if 'ε' not in self.first[nt]:
                            self.first[nt].add('ε')
                            changed = True
                    else:
                        for char in prod:
                            if char.isupper():
                                for sym in self.first.get(char, set()):
                                    if sym != 'ε' and sym not in self.first[nt]:
                                        self.first[nt].add(sym)
                                        changed = True
                                if 'ε' not in self.first.get(char, set()):
                                    break
                            else:
                                if char not in self.first[nt]:
                                    self.first[nt].add(char)
                                    changed = True
                                break

def main():
    parser = PredictiveParsingTable()
    parser.add_rule("E", ["TE'"])
    parser.add_rule("E'", ["+TE'", "ε"])
    parser.add_rule("T", ["FT'"])
    parser.add_rule("T'", ["*FT'", "ε"])
    parser.add_rule("F", ["(E)", "id"])
    
    parser.compute_first()
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab6_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 6: PREDICTIVE PARSING TABLE (LL(1))\n")
        f.write("=" * 80 + "\n\n")
        f.write("GRAMMAR:\n")
        for nt in sorted(parser.nonterminals):
            prods = " | ".join(parser.grammar[nt])
            f.write(f"{nt} -> {prods}\n")
        
        f.write("\nFIRST SETS:\n")
        for nt in sorted(parser.nonterminals):
            result_set = sorted(parser.first.get(nt, set()))
            f.write(f"FIRST({nt}) = {result_set}\n")
        
        f.write("\nLL(1) Parsing Table Construction:\n")
        f.write("- For each production A -> alpha\n")
        f.write("- Add entry M[A, a] = A -> alpha for a in FIRST(alpha)\n")
        f.write("- If epsilon in FIRST(alpha), add for b in FOLLOW(A)\n")
    
    print("Lab 6 completed! Output written to outputs/lab6_output.txt")

if __name__ == "__main__":
    main()
