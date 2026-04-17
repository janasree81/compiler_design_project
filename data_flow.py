"""
Lab 14: Implementation of Global Data Flow Analysis
Analyzes data flow across entire program
"""

from typing import Dict, Set, List
from dataclasses import dataclass, field

@dataclass
class BasicBlock:
    """Represents a basic block of code"""
    block_id: int
    instructions: List[str] = field(default_factory=list)
    gen: Set[str] = field(default_factory=set)  # Variables generated
    kill: Set[str] = field(default_factory=set)  # Variables killed
    in_set: Set[str] = field(default_factory=set)  # Live IN
    out_set: Set[str] = field(default_factory=set)  # Live OUT
    pred: List['BasicBlock'] = field(default_factory=list)  # Predecessors
    succ: List['BasicBlock'] = field(default_factory=list)  # Successors

class DataFlowAnalyzer:
    \"\"\"Performs data flow analysis\"\"\"
    def __init__(self):
        self.blocks: Dict[int, BasicBlock] = {}
        self.block_counter = 0
    
    def create_block(self, instructions: List[str]) -> BasicBlock:
        \"\"\"Create a new basic block\"\"\"
        block = BasicBlock(self.block_counter, instructions)
        self.block_counter += 1
        self.blocks[block.block_id] = block
        
        # Compute GEN and KILL sets
        for instr in instructions:
            tokens = instr.split()
            if len(tokens) >= 3:
                if tokens[1] == '=':  # Assignment: var = expr
                    var = tokens[0]
                    block.gen.add(var)
                    if var in block.kill:
                        block.kill.remove(var)
                    
                    # Variables on RHS are used
                    for token in tokens[2:]:
                        if token != '=' and not token.replace('.', '').isdigit():
                            if token not in block.gen:
                                block.kill.add(token)
        
        return block
    
    def compute_liveness(self, entry_block: int, exit_block: int):
        \"\"\"Compute live variable analysis (reaching definitions)\"\"\"
        blocks_list = sorted(self.blocks.keys())
        
        changed = True
        iteration = 0
        
        while changed:
            changed = False
            iteration += 1
            
            for block_id in blocks_list:
                block = self.blocks[block_id]
                
                # OUT[B] = Union of IN[S] for all successors S
                new_out = set()
                for succ_block in block.succ:
                    new_out.update(succ_block.in_set)
                
                if new_out != block.out_set:
                    block.out_set = new_out
                    changed = True
                
                # IN[B] = GEN[B] Union (OUT[B] - KILL[B])
                new_in = block.gen.union(block.out_set - block.kill)
                
                if new_in != block.in_set:
                    block.in_set = new_in
                    changed = True
        
        return iteration
    
    def display_analysis(self) -> str:
        \"\"\"Display analysis results\"\"\"
        result = []
        result.append("DATA FLOW ANALYSIS RESULTS:")
        result.append("=" * 80)
        
        for block_id in sorted(self.blocks.keys()):
            block = self.blocks[block_id]
            result.append(f"\nBASIC BLOCK {block_id}:")
            result.append("-" * 80)
            
            result.append("Instructions:")
            for i, instr in enumerate(block.instructions):
                result.append(f"  {i}: {instr}")
            
            result.append(f"\nGEN[{block_id}] = {sorted(block.gen)}")
            result.append(f"KILL[{block_id}] = {sorted(block.kill)}")
            result.append(f"IN[{block_id}] = {sorted(block.in_set)}")
            result.append(f"OUT[{block_id}] = {sorted(block.out_set)}")
            
            if block.pred:
                pred_ids = [b.block_id for b in block.pred]
                result.append(f"PREDECESSORS: {pred_ids}")
            
            if block.succ:
                succ_ids = [b.block_id for b in block.succ]
                result.append(f"SUCCESSORS: {succ_ids}")
        
        return "\n".join(result)

def main():
    analyzer = DataFlowAnalyzer()
    
    # Create basic blocks
    # Block 0: x = 1
    block0 = analyzer.create_block(["x = 1"])
    
    # Block 1: y = x + 1
    block1 = analyzer.create_block(["y = x + 1"])
    
    # Block 2: z = y + 2
    block2 = analyzer.create_block(["z = y + 2"])
    
    # Block 3: x = z + 1
    block3 = analyzer.create_block(["x = z + 1"])
    
    # Set up control flow graph
    block0.succ = [block1]
    block1.pred = [block0]
    block1.succ = [block2]
    block2.pred = [block1]
    block2.succ = [block3]
    block3.pred = [block2]
    
    # Perform analysis
    iterations = analyzer.compute_liveness(0, 3)
    
    import os
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'lab14_output.txt')
    with open(output_path, 'w') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 14: IMPLEMENTATION OF GLOBAL DATA FLOW ANALYSIS\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("PROGRAM:\n")
        f.write("-" * 80 + "\n")
        f.write("Block 0: x = 1\n")
        f.write("Block 1: y = x + 1\n")
        f.write("Block 2: z = y + 2\n")
        f.write("Block 3: x = z + 1\n\n")
        
        f.write("CONTROL FLOW GRAPH:\n")
        f.write("-" * 80 + "\n")
        f.write("Block0 -> Block1 -> Block2 -> Block3\n\n")
        
        f.write(analyzer.display_analysis())
        
        f.write(f"\n\nConverged in {iterations} iteration(s)\n")
        
        f.write("\n\n" + "=" * 80 + "\n")
        f.write("DATA FLOW ANALYSIS EXPLANATION:\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("BASIC CONCEPTS:\n\n")
        
        f.write("GEN[B] (Generated):\n")
        f.write("  - Set of variables assigned values in block B\n")
        f.write("  - Variables that become 'live' at end of block\n\n")
        
        f.write("KILL[B] (Killed):\n")
        f.write("  - Set of variables that are used before assignment in block B\n")
        f.write("  - Previous definitions are made irrelevant\n\n")
        
        f.write("IN[B] (Live In):\n")
        f.write("  - Set of variables that have values at entry to block B\n")
        f.write("  - Variables used before being defined in B\n")
        f.write("  - IN[B] = GEN[B] ∪ (OUT[B] - KILL[B])\n\n")
        
        f.write("OUT[B] (Live Out):\n")
        f.write("  - Set of variables that have values at exit of block B\n")
        f.write("  - Needed by successor blocks\n")
        f.write("  - OUT[B] = ∪ IN[S] for all successors S\n\n")
        
        f.write("ALGORITHM (Reaching Definitions):\n")
        f.write("  1. Initialize IN and OUT sets\n")
        f.write("  2. Compute GEN and KILL for each block\n")
        f.write("  3. Iterate until fixpoint:\n")
        f.write("     - OUT[B] = ∪ IN[S] for successors S\n")
        f.write("     - IN[B] = GEN[B] ∪ (OUT[B] - KILL[B])\n\n")
        
        f.write("APPLICATIONS:\n")
        f.write("  - Live variable analysis\n")
        f.write("  - Reaching definitions analysis\n")
        f.write("  - Available expressions analysis\n")
        f.write("  - Constant propagation\n")
        f.write("  - Dead code elimination\n")
        f.write("  - Register allocation\n\n")
        
        f.write("EXAMPLE ANALYSIS:\n")
        f.write("  - x = 1 defines x\n")
        f.write("  - y = x + 1 uses x, defines y\n")
        f.write("  - z = y + 2 uses y, defines z\n")
        f.write("  - x = z + 1 uses z, redefines x\n\n")
        
        f.write("DATA FLOW:\n")
        f.write("  x: defined in B0, used in B1\n")
        f.write("  y: defined in B1, used in B2\n")
        f.write("  z: defined in B2, used in B3\n")
    
    print("Lab 14 completed! Output written to ../outputs/lab14_output.txt")

if __name__ == "__main__":
    main()
