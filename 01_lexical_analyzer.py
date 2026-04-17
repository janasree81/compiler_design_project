"""
Lab 1: Implementation of Lexical Analyzer
Tokenizes input source code into meaningful tokens
"""

import re
from enum import Enum
from dataclasses import dataclass
from typing import List, Optional
import os

class TokenType(Enum):
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"
    OPERATOR = "OPERATOR"
    DELIMITER = "DELIMITER"
    STRING = "STRING"
    COMMENT = "COMMENT"
    WHITESPACE = "WHITESPACE"
    EOF = "EOF"

@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int

class LexicalAnalyzer:
    def __init__(self):
        self.keywords = {
            'if', 'else', 'while', 'for', 'return', 'def', 'class',
            'int', 'float', 'string', 'bool', 'void', 'public', 'private'
        }
        self.operators = {'+', '-', '*', '/', '%', '=', '==', '!=', '<', '>', '<=', '>=', '&&', '||', '!'}
        self.delimiters = {'{', '}', '(', ')', '[', ']', ';', ',', '.', ':'}
    
    def tokenize(self, source_code: str) -> List[Token]:
        tokens = []
        lines = source_code.split('\n')
        
        for line_num, line in enumerate(lines, 1):
            col = 0
            while col < len(line):
                # Skip whitespace
                if line[col].isspace():
                    col += 1
                    continue
                
                # Single-line comment
                if col + 1 < len(line) and line[col:col+2] == '//':
                    tokens.append(Token(TokenType.COMMENT, line[col:], line_num, col + 1))
                    break
                
                # String literal
                if line[col] in ('"', "'"):
                    quote = line[col]
                    end = col + 1
                    while end < len(line) and line[end] != quote:
                        end += 1
                    tokens.append(Token(TokenType.STRING, line[col:end+1], line_num, col + 1))
                    col = end + 1
                    continue
                
                # Number
                if line[col].isdigit():
                    end = col
                    while end < len(line) and (line[end].isdigit() or line[end] == '.'):
                        end += 1
                    tokens.append(Token(TokenType.NUMBER, line[col:end], line_num, col + 1))
                    col = end
                    continue
                
                # Identifier or Keyword
                if line[col].isalpha() or line[col] == '_':
                    end = col
                    while end < len(line) and (line[end].isalnum() or line[end] == '_'):
                        end += 1
                    word = line[col:end]
                    token_type = TokenType.KEYWORD if word in self.keywords else TokenType.IDENTIFIER
                    tokens.append(Token(token_type, word, line_num, col + 1))
                    col = end
                    continue
                
                # Operators and delimiters
                if line[col:col+2] in self.operators:
                    tokens.append(Token(TokenType.OPERATOR, line[col:col+2], line_num, col + 1))
                    col += 2
                elif line[col] in self.operators:
                    tokens.append(Token(TokenType.OPERATOR, line[col], line_num, col + 1))
                    col += 1
                elif line[col] in self.delimiters:
                    tokens.append(Token(TokenType.DELIMITER, line[col], line_num, col + 1))
                    col += 1
                else:
                    col += 1
        
        tokens.append(Token(TokenType.EOF, '', len(lines), len(lines[0]) if lines else 0))
        return tokens

def main():
    source_code = """
    int main() {
        // This is a comment
        int x = 10;
        float y = 3.14;
        string name = "John";
        
        if (x > 5) {
            return x + y;
        }
    }
    """
    
    analyzer = LexicalAnalyzer()
    tokens = analyzer.tokenize(source_code)
    
    # Output to file
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'outputs', 'lab1_output.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LAB 1: LEXICAL ANALYZER - TOKEN OUTPUT\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("Source Code:\n")
        f.write(source_code + "\n\n")
        
        f.write("Tokens Generated:\n")
        f.write("-" * 80 + "\n")
        f.write(f"{'Line':<6} {'Column':<8} {'Type':<15} {'Value':<30}\n")
        f.write("-" * 80 + "\n")
        
        for token in tokens:
            f.write(f"{token.line:<6} {token.column:<8} {token.type.value:<15} {repr(token.value):<30}\n")
        
        f.write("\n" + "=" * 80 + "\n")
        f.write(f"Total Tokens: {len(tokens)}\n")
        f.write(f"Keywords: {sum(1 for t in tokens if t.type == TokenType.KEYWORD)}\n")
        f.write(f"Identifiers: {sum(1 for t in tokens if t.type == TokenType.IDENTIFIER)}\n")
        f.write(f"Numbers: {sum(1 for t in tokens if t.type == TokenType.NUMBER)}\n")
        f.write(f"Operators: {sum(1 for t in tokens if t.type == TokenType.OPERATOR)}\n")
        f.write(f"Delimiters: {sum(1 for t in tokens if t.type == TokenType.DELIMITER)}\n")
    
    print("Lab 1 completed! Output written to outputs/lab1_output.txt")

if __name__ == "__main__":
    main()
