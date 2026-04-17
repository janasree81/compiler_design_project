"""Lab 2: Regex to NFA Conversion using Thompson's Construction"""
from typing import Set, List, Tuple
from enum import Enum
import os

class NFA:
    def __init__(self, start_state: int, final_state: int):
        self.start = start_state
        self.final = final_state
        self.transitions = []
        self.states = {start_state, final_state}
        self.state_counter = final_state + 1
    
    def add_transition(self, from_state: int, to_state: int, symbol: str):
        self.transitions.append((from_state, to_state, symbol))
        self.states.add(from_state)
        self.states.add(to_state)
    
    def new_state(self) -> int:
        state = self.state_counter
        self.state_counter += 1
        self.states.add(state)
        return state

class RegexToNFA:
    def __init__(self):
        self.nfa_counter = 0
    
    def create_simple_nfa(self, char: str) -> NFA:
        start = self.nfa_counter
        self.nfa_counter += 1
        final = self.nfa_counter
        self.nfa_counter += 1
        nfa = NFA(start, final)
        nfa.add_transition(start, final, char)
        return nfa
    
    def union(self, nfa1: NFA, nfa2: NFA) -> NFA:
        start = self.nfa_counter
        self.nfa_counter += 1
        final = self.nfa_counter
        self.nfa_counter += 1
        nfa = NFA(start, final)
        nfa.add_transition(start, nfa1.start, "ε")
        nfa.add_transition(start, nfa2.start, "ε")
        nfa.add_transition(nfa1.final, final, "ε")
        nfa.add_transition(nfa2.final, final, "ε")
        nfa.states.update(nfa1.states)
        nfa.states.update(nfa2.states)
        return nfa
    
    def concatenation(self, nfa1: NFA, nfa2: NFA) -> NFA:
        nfa1.add_transition(nfa1.final, nfa2.start, "ε")
        nfa2.final = self.nfa_counter
        self.nfa_counter += 1
        nfa1.final = nfa2.final
        nfa1.states.update(nfa2.states)
        nfa1.states.add(nfa2.final)
        return nfa1
    
    def kleene_star(self, nfa: NFA) -> NFA:
        start = self.nfa_counter
        self.nfa_counter += 1
        final = self.nfa_counter
        self.nfa_counter += 1
        new_nfa = NFA(start, final)
        new_nfa.add_transition(start, nfa.start, "ε")
        new_nfa.add_transition(nfa.final, final, "ε")
        new_nfa.add_transition(nfa.final, nfa.start, "ε")
        new_nfa.add_transition(start, final, "ε")
        new_nfa.states.update(nfa.states)
        return new_nfa
    
    def convert(self, regex: str) -> NFA:
        regex = regex.strip()
        if '|' in regex:
            parts = regex.split('|')
            nfa = self.convert(parts[0])
            for part in parts[1:]:
                nfa = self.union(nfa, self.convert(part))
            return nfa
        if regex.endswith('*'):
            nfa = self.convert(regex[:-1])
            return self.kleene_star(nfa)
        if len(regex) == 1:
            return self.create_simple_nfa(regex)
        nfa = self.convert(regex[0])
        for char in regex[1:]:
            nfa = self.concatenation(nfa, self.convert(char))
        return nfa

def main():
    converter = RegexToNFA()
    test_cases = [
        ("a", "Single character 'a'"),
        ("ab", "Concatenation 'ab'"),
        ("a|b", "Union 'a|b'"),
        ("a*", "Kleene star 'a*'"),
    ]
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab2_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 2: REGULAR EXPRESSION TO NFA CONVERSION\n")
        f.write("=" * 80 + "\n\n")
        
        for regex, description in test_cases:
            nfa = converter.convert(regex)
            f.write(f"Regex: {regex}\nDescription: {description}\n")
            f.write(f"Start: q{nfa.start}, Final: q{nfa.final}\n")
            f.write(f"States: {sorted(nfa.states)}\n")
            f.write(f"Transitions:\n")
            for trans in nfa.transitions:
                f.write(f"  δ(q{trans[0]}, '{trans[2]}') = q{trans[1]}\n")
            f.write("\n")
    
    print("Lab 2 completed! Output written to outputs/lab2_output.txt")

if __name__ == "__main__":
    main()
