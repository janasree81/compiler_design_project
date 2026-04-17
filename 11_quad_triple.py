"""Lab 11: Intermediate Code Generation (Quadruples and Triples)"""
import os
from dataclasses import dataclass
from typing import List

@dataclass
class Quadruple:
    op: str
    arg1: str
    arg2: str
    result: str
    
    def __repr__(self):
        return f"({self.op}, {self.arg1}, {self.arg2}, {self.result})"

@dataclass
class Triple:
    op: str
    arg1: str
    arg2: str
    
    def __repr__(self):
        return f"({self.op}, {self.arg1}, {self.arg2})"

class CodeGenerator:
    def __init__(self):
        self.quads = []
        self.triples = []
        self.var_counter = 1
    
    def gen_quad(self, op: str, arg1: str, arg2: str, result: str):
        self.quads.append(Quadruple(op, arg1, arg2, result))
    
    def gen_triple(self, op: str, arg1: str, arg2: str):
        self.triples.append(Triple(op, arg1, arg2))
        return f"t{len(self.triples)-1}"
    
    def generate_assignment(self, var: str, expr: str):
        """Generate code for assignment"""
        self.gen_quad(":=", expr, "", var)
    
    def generate_arithmetic(self, var: str, left: str, op: str, right: str):
        """Generate code for arithmetic operation"""
        temp = f"t{self.var_counter}"
        self.var_counter += 1
        self.gen_quad(op, left, right, temp)
        self.gen_quad(":=", temp, "", var)

def main():
    gen = CodeGenerator()
    
    gen.gen_quad(":=", "a", "", "t1")
    gen.gen_quad("+", "t1", "b", "t2")
    gen.gen_quad("*", "t2", "c", "t3")
    gen.gen_quad(":=", "t3", "", "x")
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab11_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 11: INTERMEDIATE CODE GENERATION\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("QUADRUPLE FORMAT: (operator, arg1, arg2, result)\n")
        f.write("----" + "-" * 76 + "\n")
        f.write("Quadruples for expression: x = a + b * c\n\n")
        for i, quad in enumerate(gen.quads):
            f.write(f"Quad {i}: {quad}\n")
        
        f.write("\n" + "=" * 80 + "\n")
        f.write("TRIPLE FORMAT: (operator, arg1, arg2)\n")
        f.write("----" + "-" * 76 + "\n")
        f.write("Triples for same expression:\n\n")
        
        gen.triples = []
        t0 = gen.gen_triple("+", "a", "b")
        t1 = gen.gen_triple("*", t0, "c")
        gen.gen_triple(":=", t1, "")
        
        for i, triple in enumerate(gen.triples):
            f.write(f"Triple {i}: {triple}\n")
        
        f.write("\n" + "=" * 80 + "\n")
        f.write("DIFFERENCES:\n")
        f.write("Quadruples: 4 fields, explicit result\n")
        f.write("Triples: 3 fields, implicit result (position-based)\n")
    
    print("Lab 11 completed! Output written to outputs/lab11_output.txt")

if __name__ == "__main__":
    main()
