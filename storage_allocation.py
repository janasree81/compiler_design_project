"""
Lab 15: Storage Allocation Strategies (Heap, Stack, Static)
Implements different memory allocation strategies for variables
"""

from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum

class AllocationStrategy(Enum):
    STATIC = "STATIC"
    STACK = "STACK"
    HEAP = "HEAP"

@dataclass
class Variable:
    name: str
    size: int
    strategy: AllocationStrategy
    scope: str  # global, local, etc.
    lifetime: str  # permanent, temporary, etc.

class StorageAllocator:
    def __init__(self):
        self.static_memory = {}
        self.stack_memory = {}
        self.heap_memory = {}
        
        self.static_offset = 0
        self.stack_offset = 0
        self.heap_offset = 0
        
        self.static_vars: List[Variable] = []
        self.stack_vars: List[Variable] = []
        self.heap_vars: List[Variable] = []
    
    def allocate_static(self, var: Variable) -> int:
        """Allocate variable in static memory (global variables)"""
        address = self.static_offset
        self.static_memory[var.name] = {
            'address': address,
            'size': var.size,
            'type': 'static'
        }
        self.static_offset += var.size
        self.static_vars.append(var)
        return address
    
    def allocate_stack(self, var: Variable) -> int:
        \"\"\"Allocate variable on stack (local variables)\"\"\"
        address = self.stack_offset
        self.stack_memory[var.name] = {
            'address': address,
            'size': var.size,
            'type': 'stack'
        }
        self.stack_offset += var.size
        self.stack_vars.append(var)
        return address
    
    def deallocate_stack(self, var_name: str):
        \"\"\"Deallocate from stack when out of scope\"\"\"
        if var_name in self.stack_memory:
            var_info = self.stack_memory[var_name]
            self.stack_offset -= var_info['size']
            del self.stack_memory[var_name]
    
    def allocate_heap(self, var: Variable) -> int:
        \"\"\"Allocate variable on heap (dynamic memory)\"\"\"
        address = self.heap_offset
        self.heap_memory[var.name] = {
            'address': address,
            'size': var.size,
            'type': 'heap'
        }
        self.heap_offset += var.size
        self.heap_vars.append(var)
        return address
    
    def deallocate_heap(self, var_name: str):
        \"\"\"Deallocate from heap (manual management)\"\"\"
        if var_name in self.heap_memory:
            var_info = self.heap_memory[var_name]
            self.heap_offset -= var_info['size']
            del self.heap_memory[var_name]
    
    def allocate_variable(self, var: Variable) -> int:
        \"\"\"Auto-allocate based on strategy\"\"\"
        if var.strategy == AllocationStrategy.STATIC:
            return self.allocate_static(var)
        elif var.strategy == AllocationStrategy.STACK:
            return self.allocate_stack(var)
        elif var.strategy == AllocationStrategy.HEAP:
            return self.allocate_heap(var)
    
    def get_memory_layout(self) -> str:
        \"\"\"Display memory layout\"\"\"
        result = []
        
        result.append("MEMORY LAYOUT:")
        result.append("=" * 80)
        
        result.append("\nSTATIC SEGMENT (Global Variables):")
        result.append("-" * 80)
        if self.static_memory:
            result.append(f"{'Name':<15}{'Address':<15}{'Size':<10}{'Type':<15}")
            result.append("-" * 80)
            for var_name, info in sorted(self.static_memory.items()):
                result.append(f"{var_name:<15}{info['address']:<15}{info['size']:<10}{'static':<15}")
            result.append(f"Total Static Memory: {self.static_offset} bytes")
        else:
            result.append("(Empty)")
        
        result.append("\n\nSTACK SEGMENT (Local Variables):")
        result.append("-" * 80)
        if self.stack_memory:
            result.append(f"{'Name':<15}{'Address':<15}{'Size':<10}{'Type':<15}")
            result.append("-" * 80)
            for var_name, info in sorted(self.stack_memory.items()):
                result.append(f"{var_name:<15}{info['address']:<15}{info['size']:<10}{'stack':<15}")
            result.append(f"Total Stack Usage: {self.stack_offset} bytes")
        else:
            result.append("(Empty)")
        
        result.append("\n\nHEAP SEGMENT (Dynamic Variables):")
        result.append("-" * 80)
        if self.heap_memory:
            result.append(f"{'Name':<15}{'Address':<15}{'Size':<10}{'Type':<15}")
            result.append("-" * 80)
            for var_name, info in sorted(self.heap_memory.items()):
                result.append(f"{var_name:<15}{info['address']:<15}{info['size']:<10}{'heap':<15}")
            result.append(f"Total Heap Usage: {self.heap_offset} bytes")
        else:
            result.append("(Empty)")
        
        return "\n".join(result)
    
    def get_variable_info(self) -> str:
        \"\"\"Get detailed variable information\"\"\"
        result = []
        
        result.append("VARIABLE ALLOCATION INFORMATION:")
        result.append("=" * 80)
        
        all_vars = self.static_vars + self.stack_vars + self.heap_vars
        
        if all_vars:
            result.append(f"{'Name':<15}{'Size':<10}{'Strategy':<12}{'Scope':<12}{'Lifetime':<15}")
            result.append("-" * 80)
            for var in all_vars:
                result.append(f"{var.name:<15}{var.size:<10}{var.strategy.value:<12}{var.scope:<12}{var.lifetime:<15}")
        
        return "\n".join(result)

def main():
    allocator = StorageAllocator()
    
    # Allocate variables
    # Static (global) variables
    allocator.allocate_variable(Variable('count', 4, AllocationStrategy.STATIC, 'global', 'permanent'))
    allocator.allocate_variable(Variable('total', 4, AllocationStrategy.STATIC, 'global', 'permanent'))
    allocator.allocate_variable(Variable('PI', 8, AllocationStrategy.STATIC, 'global', 'permanent'))
    
    # Stack (local) variables
    allocator.allocate_variable(Variable('x', 4, AllocationStrategy.STACK, 'local', 'temporary'))
    allocator.allocate_variable(Variable('y', 4, AllocationStrategy.STACK, 'local', 'temporary'))
    allocator.allocate_variable(Variable('name', 20, AllocationStrategy.STACK, 'local', 'temporary'))
    
    # Heap (dynamic) variables
    allocator.allocate_variable(Variable('array', 100, AllocationStrategy.HEAP, 'dynamic', 'dynamic'))
    allocator.allocate_variable(Variable('buffer', 50, AllocationStrategy.HEAP, 'dynamic', 'dynamic'))
    
    import os
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'lab15_output.txt')
    with open(output_path, 'w') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 15: STORAGE ALLOCATION STRATEGIES (HEAP, STACK, STATIC)\n")
        f.write("=" * 80 + "\n\n")
        
        f.write(allocator.get_memory_layout())
        
        f.write("\n\n" + "=" * 80 + "\n\n")
        f.write(allocator.get_variable_info())
        
        f.write("\n\n" + "=" * 80 + "\n")
        f.write("STORAGE ALLOCATION STRATEGIES:\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("1. STATIC ALLOCATION:\n")
        f.write("-" * 80 + "\n")
        f.write("   CHARACTERISTICS:\n")
        f.write("     - Memory allocated at compile time\n")
        f.write("     - Fixed addresses throughout program execution\n")
        f.write("     - Used for global variables and constants\n")
        f.write("     - Size must be known at compile time\n\n")
        f.write("   ADVANTAGES:\n")
        f.write("     - Fast allocation (no runtime overhead)\n")
        f.write("     - Deterministic memory usage\n")
        f.write("     - Easy debugging (fixed addresses)\n\n")
        f.write("   DISADVANTAGES:\n")
        f.write("     - Fixed memory size\n")
        f.write("     - Cannot be freed during execution\n")
        f.write("     - Wastes memory for unused variables\n\n")
        f.write("   EXAMPLES:\n")
        f.write("     - Global variables: count, total, PI\n")
        f.write("     - Array sizes determined at compile time\n\n")
        
        f.write("2. STACK ALLOCATION:\n")
        f.write("-" * 80 + "\n")
        f.write("   CHARACTERISTICS:\n")
        f.write("     - Memory allocated/deallocated at runtime\n")
        f.write("     - LIFO (Last-In-First-Out) structure\n")
        f.write("     - Used for local variables and function parameters\n")
        f.write("     - Automatic deallocation when scope ends\n\n")
        f.write("   ADVANTAGES:\n")
        f.write("     - Efficient memory usage\n")
        f.write("     - Automatic memory management\n")
        f.write("     - Fast allocation/deallocation\n")
        f.write("     - Good for nested scopes\n\n")
        f.write("   DISADVANTAGES:\n")
        f.write("     - Limited size (stack overflow possible)\n")
        f.write("     - Cannot persist after scope exits\n")
        f.write("     - Memory overhead for scope management\n\n")
        f.write("   EXAMPLES:\n")
        f.write("     - Local function variables: x, y\n")
        f.write("     - Function parameters\n")
        f.write("     - Return addresses\n\n")
        
        f.write("3. HEAP ALLOCATION:\n")
        f.write("-" * 80 + "\n")
        f.write("   CHARACTERISTICS:\n")
        f.write("     - Memory allocated dynamically at runtime\n")
        f.write("     - Controlled by programmer (or garbage collector)\n")
        f.write("     - Used for dynamic data structures\n")
        f.write("     - Size determined at runtime\n\n")
        f.write("   ADVANTAGES:\n")
        f.write("     - Flexible size allocation\n")
        f.write("     - Long lifetime (until explicitly freed)\n")
        f.write("     - Large memory available\n")
        f.write("     - Support for dynamic structures\n\n")
        f.write("   DISADVANTAGES:\n")
        f.write("     - Slower allocation/deallocation\n")
        f.write("     - Fragmentation possible\n")
        f.write("     - Memory leaks if not managed\n")
        f.write("     - Runtime overhead\n\n")
        f.write("   EXAMPLES:\n")
        f.write("     - Dynamic arrays\n")
        f.write("     - Linked lists\n")
        f.write("     - Objects created at runtime\n\n")
        
        f.write("=" * 80 + "\n")
        f.write("MEMORY LAYOUT (TYPICAL):\n")
        f.write("=" * 80 + "\n\n")
        f.write("HIGH ADDRESSES:\n")
        f.write("    ┌─────────────────────┐\n")
        f.write("    │   STACK             │  <- Grows downward\n")
        f.write("    │   (local variables) │\n")
        f.write("    ├─────────────────────┤\n")
        f.write("    │                     │  <- Unused space\n")
        f.write("    │                     │\n")
        f.write("    ├─────────────────────┤\n")
        f.write("    │   HEAP              │  <- Grows upward\n")
        f.write("    │   (dynamic memory)  │\n")
        f.write("    ├─────────────────────┤\n")
        f.write("    │   STATIC/DATA       │  <- Fixed at compile time\n")
        f.write("    │   (globals)         │\n")
        f.write("    ├─────────────────────┤\n")
        f.write("    │   TEXT/CODE         │  <- Program code\n")
        f.write("    │   (read-only)       │\n")
        f.write("    └─────────────────────┘\n")
        f.write("LOW ADDRESSES\n\n")
        
        f.write("ALLOCATION DECISION TREE:\n")
        f.write("  - Size known at compile time? YES -> Static\n")
        f.write("  - Needs function scope only? YES ->\n")
        f.write("    - Deallocate when function exits? YES -> Stack\n")
        f.write("    - NO -> Static\n")
        f.write("  - Size/lifetime determined at runtime? YES -> Heap\n")
    
    print("Lab 15 completed! Output written to ../outputs/lab15_output.txt")

if __name__ == "__main__":
    main()
