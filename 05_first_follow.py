"""Lab 5: FIRST and FOLLOW Computation"""
from typing import Dict, Set, List
from collections import defaultdict
import os

class FirstFollowComputation:
    def __init__(self):
        self.grammar = {}
        self.first = defaultdict(set)
        self.follow = defaultdict(set)
        self.nonterminals = set()
    
    def add_rule(self, nonterminal: str, productions: List[str]):
        self.grammar[nonterminal] = productions
        self.nonterminals.add(nonterminal)
    
    def compute_first(self):
        for nt in self.nonterminals:
            self.first[nt] = set()
        
        changed = True
        while changed:
            changed = False
            for nt, productions in self.grammar.items():
                for prod in productions:
                    if not prod or prod == 'ε':
                        if 'ε' not in self.first[nt]:
                            self.first[nt].add('ε')
                            changed = True
                    else:
                        for char in prod:
                            if char in self.nonterminals:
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
        return self.first
    
    def compute_follow(self, start_symbol: str):
        self.follow[start_symbol].add('$')
        changed = True
        while changed:
            changed = False
            for nt, productions in self.grammar.items():
                for prod in productions:
                    for i, char in enumerate(prod):
                        if char in self.nonterminals:
                            rest = prod[i+1:]
                            if rest:
                                for sym in rest:
                                    if sym in self.nonterminals:
                                        for s in self.first.get(sym, set()):
                                            if s != 'ε' and s not in self.follow[char]:
                                                self.follow[char].add(s)
                                                changed = True
                                        if 'ε' not in self.first.get(sym, set()):
                                            break
                                    else:
                                        if sym not in self.follow[char]:
                                            self.follow[char].add(sym)
                                            changed = True
                                        break
                            else:
                                for sym in self.follow[nt]:
                                    if sym not in self.follow[char]:
                                        self.follow[char].add(sym)
                                        changed = True
        return self.follow

def main():
    ff = FirstFollowComputation()
    ff.add_rule("E", ["TE'"])
    ff.add_rule("E'", ["+TE'", "ε"])
    ff.add_rule("T", ["FT'"])
    ff.add_rule("T'", ["*FT'", "ε"])
    ff.add_rule("F", ["(E)", "id"])
    
    ff.compute_first()
    ff.compute_follow("E")
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab5_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 5: FIRST AND FOLLOW COMPUTATION\n")
        f.write("=" * 80 + "\n\n")
        f.write("GRAMMAR:\n")
        for nt in sorted(ff.nonterminals):
            prods = " | ".join(ff.grammar[nt])
            f.write(f"{nt} -> {prods}\n")
        
        f.write("\nFIRST SETS:\n")
        for nt in sorted(ff.nonterminals):
            first_set = sorted(ff.first.get(nt, set()))
            f.write(f"FIRST({nt}) = {first_set}\n")
        
        f.write("\nFOLLOW SETS:\n")
        for nt in sorted(ff.nonterminals):
            follow_set = sorted(ff.follow.get(nt, set()))
            f.write(f"FOLLOW({nt}) = {follow_set}\n")
    
    print("Lab 5 completed! Output written to outputs/lab5_output.txt")

if __name__ == "__main__":
    main()
