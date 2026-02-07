from Token import *
from typing import *
import re
import os

class LexicalError(Exception):
    def __init__(self, msg: str) -> None:
        self.msg = msg

class Lexer:
    # give back list of tokens from a lexed tinypy program
    
    def __init__(self):
        # keywords check before identifiers
        self.keywords = {"if", "else", "print", "input", "while", "for", "def", "return", "in", "range"}

        # order matters: more specific patterns come first
        self.regex_table = [
            (r'^[0-9]+\.[0-9]+$', TokenType.FLOAT),
            (r'^[0-9]+$', TokenType.INTEGER),
            (r'^"[^"]*"$', TokenType.STRING),
            (r'^(==|!=|<=|>=|<|>)$', TokenType.MULTIMATCH),  # comparisons
            (r'^[+\-*/=]$', TokenType.MULTIMATCH),  # operators
            (r'^[:,()]$', TokenType.MULTIMATCH),  # delimiters
            (r'^[a-zA-Z][a-zA-Z0-9_]*$', TokenType.IDENTIFIER),
            (r'^\n$', TokenType.NEWLINE),
            (r'^[ \t]+$', TokenType.WHITESPACE),
        ]


    def tokenize(self, filename: str) -> List[Token]:
        # open file
        # use getNextToken 
        # build and return list of all identified tokens 
        # each token will be represented as token obj
        
        tokens = []
        with open(filename, "r") as input_file:
            line_num = 1
            col_num = 1
            last_char = ""

            while True:
                result = self.getNextToken(input_file, last_char, line_num)

                if result is None:
                    # end of file (EOF)
                    break
                
                token, last_char = result

                if token is None:
                    # char not found
                    raise LexicalError(f"char not found at line {line_num}, column {col_num}")
                
                # update line tracking
                if token.type == TokenType.NEWLINE:
                    line_num += 1
                    col_num = 1
                else:
                    col_num += len(token.lexeme)

                tokens.append(token)
        return tokens



    def getNextToken(self, input_file: TextIO, last_char: str, line_num: int) -> Optional[Tuple[Optional[Token], str]]:
        '''
        read one character at a time and identify next token

        parameters:
            input_file: already opened file handle
            last_char: last character read
            line_num: current line # for token making

        returns:
            tuple of (token, last_char_read) or none if eof
            returns(none, last_char) if illegal character
        '''

        current_word = last_char
        prev_word = ""
        prev_match_type = None

        # if no last_char, read first char
        if not last_char:
            char = input_file.read(1)
            if not char:
                return None # eof
            current_word = char
        else:
            char = last_char

        # handle comments - read until end of line
        if char == "#":
            current_word = char
            while True:
                char = input_file.read(1)
                if not char or char == "\n":
                    # comment complete (treat like whitespace)
                    token = Token(TokenType.WHITESPACE, current_word, line_num)
                    return (token, char if char else "")
                current_word += char

        # handle strings - read until closing quote
        if char == '"':
            current_word = char
            while True:
                char = input_file.read(1)
                if not char or char == "\n":
                    # eof or newline before string closed - illegal
                    return (None, char if char else "")
                
                current_word += char

                if char == '"':
                    # string done
                    token = Token(TokenType.STRING, current_word, line_num)
                    next_char = input_file.read(1)
                    return (token, next_char)
        # build character by character
        while True:
            # check if current_word cmatches any pattten
            current_match_type = self._get_token_type(current_word)

            if current_match_type is not None:
                prev_word = current_word
                prev_match_type = current_match_type
            
            # read next character
            char = input_file.read(1)

            if not char:
                # eof - return last matched token if any
                if prev_match_type is not None:
                    token = self._create_token(prev_match_type, prev_word, line_num)
                    return (token, "")
                else:
                    # no match found - illegal if content is there
                    if current_word.strip():
                        return (None, "")
                    return None

            # check for newline
            if char == "\n":
                if prev_match_type == TokenType.NEWLINE:
                    # already have newline token
                    token = self._create_token(prev_match_type, prev_word, line_num)
                    return (token, char)
                elif prev_match_type is not None:
                    # have token, newline is next
                    token = self._create_token(prev_match_type, prev_word, line_num)
                    return (token, char)
                else:
                    # newli8ne is token
                    token = Token(TokenType.NEWLINE, char, line_num)
                    return(token, "")
            
            # try adding char to current_word
            test_word = current_word + char
            test_match = self._get_token_type(test_word)

            # handling floats - if have int and see dot -> keep building even though X. doesnt match FLOAT yet
            is_building_float = (prev_match_type == TokenType.INTEGER and char == ".")
            if is_building_float:
                # continue building - can become float
                current_word = test_word
                continue

            if test_match is not None:
                # still matching, continue build
                current_word = test_word
                prev_word = test_word
                prev_match_type = test_match

            else:
                # no longer matching
                if prev_match_type is not None:
                    # match before adding char
                    token = self._create_token(prev_match_type, prev_word, line_num)
                    return (token, char)
                else:
                    return (None, char)
        
    def _get_token_type(self, word: str) -> Optional[TokenType]:
        # check if word matches any token pattern
        if not word:
            return None
        
        # check for keywords
        if word in self.keywords:
            return TokenType.KEYWORD
        
        #check regex patterns
        for pattern, token_type in self.regex_table:
            if re.match(pattern, word):
                return token_type
        
        return None
    
    def _create_token(self, token_type: TokenType, lexeme: str, line_num: int) -> Token:
        # create token, handing multimatch types
        if token_type == TokenType.MULTIMATCH:
            token_type = TokenType.getMatch(lexeme)
        return Token(token_type, lexeme, line_num)
    

def main() -> None:
    lexer = Lexer()

    # test with complex.py
    print("testing with complex.py")
    try:
        tokens = lexer.tokenize("complex.py")
        for token in tokens:
            if token.type != TokenType.WHITESPACE: # skip whitespace for cleaner output
                print(token)
    except LexicalError as err:
        print(f"Lexical Error: {err}")
    except FileNotFoundError as err:
        print(f"file not found. make sure that complex.py exists")
    print("\n\n\n")

    print("testing with complex2.py")
    try:
        tokens = lexer.tokenize("complex2.py")
        for token in tokens:
            if token.type != TokenType.WHITESPACE:
                print(token)
    except LexicalError as err:
        print(f"Lexical Error: {err}")
    except FileNotFoundError as err:
        print(f"file not found. make sure that complex.py exists")
    print("\n\n\n")

    print("testing simple example")
    # create simple test file
    with open('test_simple.py', 'w') as f:
        f.write('x = 10\n')
        f.write('if x > 5:\n')
        f.write('    print("hello")\n')

    try:
        tokens = lexer.tokenize('test_simple.py')
        for token in tokens:
            if token.type != TokenType.WHITESPACE:
                print(token)
    except LexicalError as err:
        print(f"lexical error: {err}")
    print("\n\n\n")
    
    # test with illegal char
    print("testing with illegal char - @")
    with open('test_illegal.py', 'w') as f:
        f.write('x = 10\n')
        f.write('y @ 5\n')  # @ is illegal
    
    try:
        tokens = lexer.tokenize('test_illegal.py')
        for token in tokens:
            print(token)
    except LexicalError as err:
        print(f"lexical error: {err}")


if __name__ == "__main__":
    main()
