"""Lab 4: Elimination of Ambiguity, Left Recursion and Left Factoring"""
from typing import Dict, Set, List
import os

class GrammarTransformer:
    def __init__(self):
        self.grammar = {}
    
    def add_rule(self, nonterminal: str, productions: List[str]):
        self.grammar[nonterminal] = productions
    
    def remove_left_recursion(self):
        result = {}
        for nt in sorted(self.grammar.keys()):
            productions = self.grammar[nt]
            alpha, beta = [], []
            for prod in productions:
                if prod and prod[0] == nt:
                    alpha.append(prod[2:] if len(prod) > len(nt) else "")
                else:
                    beta.append(prod)
            if alpha:
                new_nt = nt + "'"
                result[nt] = [b + new_nt for b in beta if b]
                result[new_nt] = [a + new_nt for a in alpha if a] + ["ε"]
            else:
                result[nt] = productions
        self.grammar = result
        return self.grammar

def main():
    transformer = GrammarTransformer()
    transformer.add_rule("E", ["E+T", "T"])
    transformer.add_rule("T", ["T*F", "F"])
    transformer.add_rule("F", ["(E)", "id"])
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab4_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 4: ELIMINATION OF AMBIGUITY, LEFT RECURSION & LEFT FACTORING\n")
        f.write("=" * 80 + "\n\n")
        f.write("ORIGINAL GRAMMAR (with Left Recursion):\n")
        for nt in sorted(transformer.grammar.keys()):
            prods = " | ".join(transformer.grammar[nt])
            f.write(f"{nt} -> {prods}\n")
        
        f.write("\nTRANSFORMED GRAMMAR (Left Recursion Removed):\n")
        transformer.remove_left_recursion()
        for nt in sorted(transformer.grammar.keys()):
            prods = " | ".join(transformer.grammar[nt])
            f.write(f"{nt} -> {prods}\n")
        
        f.write("\nAlgorithm Explanation:\n")
        f.write("- All left recursion A -> Aα | β converted to:\n")
        f.write("  A -> βA', A' -> αA' | ε\n")
        f.write("- This enables top-down/LL parsing\n")
    
    print("Lab 4 completed! Output written to outputs/lab4_output.txt")

if __name__ == "__main__":
    main()
