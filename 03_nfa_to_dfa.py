"""Lab 3: NFA to DFA Conversion using Subset Construction"""
from typing import Set, Dict, FrozenSet, List, Tuple
import os

class NFAToDFA:
    def __init__(self):
        self.dfa_states = {}
        self.dfa_transitions = {}
        self.dfa_counter = 0
    
    def epsilon_closure(self, nfa_states: Set[int], transitions: Dict) -> Set[int]:
        closure = set(nfa_states)
        stack = list(nfa_states)
        while stack:
            state = stack.pop()
            if (state, 'ε') in transitions:
                for next_state in transitions[(state, 'ε')]:
                    if next_state not in closure:
                        closure.add(next_state)
                        stack.append(next_state)
        return closure
    
    def move(self, states: Set[int], symbol: str, transitions: Dict) -> Set[int]:
        result = set()
        for state in states:
            if (state, symbol) in transitions:
                result.update(transitions[(state, symbol)])
        return result
    
    def convert(self, nfa_start: int, nfa_final: int, nfa_transitions: List[Tuple], all_nfa_states: Set[int], symbols: Set[str]):
        transitions = {}
        for from_state, symbol, to_state in nfa_transitions:
            if (from_state, symbol) not in transitions:
                transitions[(from_state, symbol)] = set()
            transitions[(from_state, symbol)].add(to_state)
        
        dfa_start_set = frozenset(self.epsilon_closure({nfa_start}, transitions))
        dfa_states = {dfa_start_set: 0}
        state_map = {0: dfa_start_set}
        self.dfa_counter = 1
        
        accepting_states = set()
        if nfa_final in dfa_start_set:
            accepting_states.add(0)
        
        dfa_trans = {}
        unmarked = [dfa_start_set]
        
        while unmarked:
            current_set = unmarked.pop(0)
            current_id = dfa_states[current_set]
            
            for symbol in symbols:
                if symbol == 'ε':
                    continue
                moved = self.move(current_set, symbol, transitions)
                new_set = frozenset(self.epsilon_closure(moved, transitions))
                
                if new_set:
                    if new_set not in dfa_states:
                        dfa_states[new_set] = self.dfa_counter
                        state_map[self.dfa_counter] = new_set
                        unmarked.append(new_set)
                        if nfa_final in new_set:
                            accepting_states.add(self.dfa_counter)
                        self.dfa_counter += 1
                    
                    new_id = dfa_states[new_set]
                    dfa_trans[(current_id, symbol)] = new_id
        
        return {'start': 0, 'states': set(dfa_states.values()), 'transitions': dfa_trans, 'accepting': accepting_states, 'state_map': state_map}

def main():
    converter = NFAToDFA()
    nfa_start, nfa_final = 0, 10
    nfa_transitions = [(0, 'ε', 1), (0, 'ε', 7), (1, 'ε', 2), (1, 'ε', 4), (2, 'a', 3), (3, 'ε', 6), (4, 'b', 5), (5, 'ε', 6), (6, 'ε', 1), (6, 'ε', 7), (7, 'a', 8), (8, 'b', 9), (9, 'b', 10)]
    all_nfa_states = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
    symbols = {'a', 'b', 'ε'}
    
    dfa = converter.convert(nfa_start, nfa_final, nfa_transitions, all_nfa_states, symbols)
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab3_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 3: NFA TO DFA CONVERSION (Subset Construction)\n")
        f.write("=" * 80 + "\n\n")
        f.write("Example: NFA for (a|b)*abb\n")
        f.write(f"Total NFA States: {len(all_nfa_states)}\n")
        f.write(f"Total DFA States: {len(dfa['states'])}\n")
        f.write(f"Accepting States: {len(dfa['accepting'])}\n\n")
        f.write(f"DFA Start State: q{dfa['start']}\n")
        f.write(f"DFA States: {sorted(dfa['states'])}\n")
        f.write(f"DFA Accepting States: {sorted(dfa['accepting'])}\n\n")
        f.write("Transitions:\n")
        for (state, symbol), next_state in sorted(dfa['transitions'].items()):
            f.write(f"  δ(q{state}, '{symbol}') = q{next_state}\n")
    
    print("Lab 3 completed! Output written to outputs/lab3_output.txt")

if __name__ == "__main__":
    main()
