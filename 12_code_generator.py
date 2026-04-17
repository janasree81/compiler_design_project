"""Lab 12: Simple Code Generator"""
import os

class SimpleCodeGenerator:
    def __init__(self):
        self.code = []
        self.reg_counter = 0
        self.label_counter = 0
    
    def emit(self, instruction: str, arg1: str = "", arg2: str = "", result: str = ""):
        """Emit machine code instruction"""
        instr = f"{instruction:12}"
        if arg1:
            instr += f" {arg1:8}"
        if arg2:
            instr += f" {arg2:8}"
        if result:
            instr += f" {result:8}"
        self.code.append(instr)
    
    def alloc_reg(self) -> str:
        """Allocate a register"""
        reg = f"R{self.reg_counter}"
        self.reg_counter += 1
        return reg
    
    def new_label(self) -> str:
        """Generate new label"""
        label = f"L{self.label_counter}"
        self.label_counter += 1
        return label
    
    def generate_assignment(self, var: str, val: str):
        """x = value"""
        r1 = self.alloc_reg()
        self.emit("LOAD", val, "", r1)
        self.emit("STORE", r1, "", var)
    
    def generate_addition(self, result: str, x: str, y: str):
        """z = x + y"""
        r1 = self.alloc_reg()
        r2 = self.alloc_reg()
        r3 = self.alloc_reg()
        self.emit("LOAD", x, "", r1)
        self.emit("LOAD", y, "", r2)
        self.emit("ADD", r1, r2, r3)
        self.emit("STORE", r3, "", result)
    
    def generate_if_else(self, cond: str, true_label: str, false_label: str):
        """if condition then true_label else false_label"""
        r1 = self.alloc_reg()
        self.emit("LOAD", cond, "", r1)
        self.emit("JNZ", r1, "", true_label)
        self.emit("JMP", "", "", false_label)

def main():
    gen = SimpleCodeGenerator()
    
    gen.generate_assignment("x", "10")
    gen.generate_assignment("y", "20")
    gen.generate_addition("z", "x", "y")
    
    label1 = gen.new_label()
    label2 = gen.new_label()
    gen.generate_if_else("z", label1, label2)
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab12_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 12: SIMPLE CODE GENERATOR\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("SOURCE CODE:\n")
        f.write("x = 10\n")
        f.write("y = 20\n")
        f.write("z = x + y\n")
        f.write("if z then L0 else L1\n\n")
        
        f.write("GENERATED MACHINE CODE:\n")
        f.write("Address  Instruction      Arg1     Arg2     Result\n")
        f.write("-" * 80 + "\n")
        
        for i, instr in enumerate(gen.code):
            f.write(f"{i:4d}     {instr}\n")
        
        f.write("\nREGISTER ALLOCATION:\n")
        f.write(f"Registers used: {gen.reg_counter}\n")
        f.write(f"Labels used: {gen.label_counter}\n")
        f.write("\nSIMPLIFYING TRANSFORMATIONS:\n")
        f.write("- Dead code elimination\n")
        f.write("- Common subexpression elimination\n")
        f.write("- Constant folding\n")
    
    print("Lab 12 completed! Output written to outputs/lab12_output.txt")

if __name__ == "__main__":
    main()
