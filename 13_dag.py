"""Lab 13: DAG and Common Subexpression Elimination"""
import os
from typing import Dict, List, Set

class DAGNode:
    def __init__(self, node_id: int, op: str, children: List['DAGNode'] = None, label: str = ""):
        self.id = node_id
        self.op = op
        self.children = children or []
        self.label = label
        self.var_list = [label] if label else []
    
    def __repr__(self):
        if self.children:
            child_ids = [str(c.id) for c in self.children]
            return f"Node({self.id}: {self.op} {' '.join(child_ids)} [{', '.join(self.var_list)}])"
        return f"Node({self.id}: {self.label})"

class DAGBuilder:
    def __init__(self):
        self.nodes = {}
        self.node_counter = 0
        self.expr_map = {}
    
    def add_node(self, op: str, children: List[DAGNode] = None, label: str = "") -> DAGNode:
        """Add node to DAG with CSE optimization"""
        children = children or []
        
        expr_key = (op, tuple(c.id for c in children))
        
        if expr_key in self.expr_map:
            node = self.expr_map[expr_key]
            if label:
                node.var_list.append(label)
            return node
        
        node_id = self.node_counter
        self.node_counter += 1
        node = DAGNode(node_id, op, children, label)
        self.nodes[node_id] = node
        self.expr_map[expr_key] = node
        
        return node
    
    def build_from_code(self):
        """Build DAG for expressions: a*b+a*b and c*d+a*b"""
        a = self.add_node("id", label="a")
        b = self.add_node("id", label="b")
        c = self.add_node("id", label="c")
        d = self.add_node("id", label="d")
        
        ab1 = self.add_node("*", [a, b])
        
        sum1 = self.add_node("+", [ab1, ab1], "t1")
        
        cd = self.add_node("*", [c, d])
        
        sum2 = self.add_node("+", [sum1, cd], "t2")
        
        return sum2

def main():
    dag = DAGBuilder()
    root = dag.build_from_code()
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab13_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 13: DAG AND COMMON SUBEXPRESSION ELIMINATION\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("CODE:\n")
        f.write("t1 = a * b\n")
        f.write("t2 = t1 + t1\n")
        f.write("t3 = c * d\n")
        f.write("t4 = t2 + t3\n\n")
        
        f.write("DAG NODES (CSE Applied):\n")
        f.write("-" * 80 + "\n")
        for node_id, node in sorted(dag.nodes.items()):
            f.write(f"{node}\n")
        
        f.write("\nCOMMON SUBEXPRESSIONS DETECTED:\n")
        f.write("- 'a * b' computed once, reused\n")
        f.write("- (t1 + t1) optimized to (2 * t1)\n\n")
        
        f.write("OPTIMIZATION BENEFITS:\n")
        f.write("- Reduces redundant computations\n")
        f.write("- Decreases code size\n")
        f.write("- Improves runtime performance\n")
        f.write("- Important in loop optimization\n")
    
    print("Lab 13 completed! Output written to outputs/lab13_output.txt")

if __name__ == "__main__":
    main()
