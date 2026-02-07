from __future__ import annotations
from enum import Enum

class TokenType(Enum):
    KEYWORD      = 0
    IDENTIFIER   = 1
    FLOAT        = 2
    INTEGER      = 3
    STRING       = 4
    EQUALS       = 5
    NOT_EQUALS   = 6
    LESS_THAN    = 7
    LT_EQUALS    = 8
    GREATER_THAN = 9
    GT_EQUALS    = 10
    ASSIGN       = 11
    PLUS         = 12
    MINUS        = 13
    MULTIPLY     = 14
    DIVIDE       = 15
    COLON        = 16
    COMMA        = 17
    LPAREN       = 18
    RPAREN       = 19
    NEWLINE      = 20
    WHITESPACE   = 21
    MULTIMATCH   = 22

    def __str__(self)  -> str: return self.name
    def __repr__(self) -> str: return self.name

    @staticmethod
    def getMatch(token: str) -> TokenType:
        if token == "==": return TokenType.EQUALS
        if token == "!=": return TokenType.NOT_EQUALS
        if token == "<":  return TokenType.LESS_THAN
        if token == "<=": return TokenType.LT_EQUALS
        if token == ">":  return TokenType.GREATER_THAN
        if token == ">=": return TokenType.GT_EQUALS
        if token == "=":  return TokenType.ASSIGN
        if token == "+":  return TokenType.PLUS
        if token == "-":  return TokenType.MINUS
        if token == "*":  return TokenType.MULTIPLY
        if token == "/":  return TokenType.DIVIDE
        if token == ":":  return TokenType.COLON
        if token == ",":  return TokenType.COMMA
        if token == "(":  return TokenType.LPAREN
        if token == ")":  return TokenType.RPAREN

class Token:
    '''
    characterized by its type (TokenType), lexeme (str), and line number (int) of program where it occurs 
    include 3 @property decorated getter methods named type, lexeme, and line_number
    include main with tests
        logic around call to main so its not executed whenever token is imported by other programs
    '''
    __slots__ = ("_type", "_lexeme", "_line_number")

    def __init__(self, token_type: TokenType, lexeme: str, line_number: int):
        self._type = token_type
        self._lexeme = lexeme
        self._line_number = line_number
    
    @property
    def type(self) -> TokenType:
        return self._type
    @property
    def lexeme(self) -> str:
        return self._lexeme
    @property
    def line_number(self) -> int:
        return self._line_number
    
    def __str__(self)-> str:
        return f"token({self._type}, '{self._lexeme}', line {self._line_number})"

    def __repr__(self) -> str:
        return self.__str__()
    

def main() -> None:
    # test TokenType.enum
    t = TokenType.INTEGER
    print(t)
    print(t.value)
    print(t.name)

    # test Token class
    token1 = Token(TokenType.INTEGER, "42", 1)
    print(token1)
    print(f"type: {token1.type}")
    print(f"value: {token1.lexeme}")
    print(f"line: {token1.line_number}")
    print("\n")
    token2 = Token(TokenType.IDENTIFIER, "variable_name", 5)
    print(f"token 2: {token2}")
    print("\n")
    token3 = Token(TokenType.FLOAT, "3.14", 10)
    print(f"token 3: {token3}")
    print("\n")
    token4 = Token(TokenType.STRING, '"hello world"', 7)
    print(f"token 4: {token4}")
    print("\n")
    

    

if __name__ == "__main__":
    main()