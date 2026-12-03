import re #import py's library of regular expressions

#  I intend to make an expression calculator
# sections are denoted by pound symbols with labels

#############  TYPES  #####################
#design decision: decided to make each type one line, 
#and remove the set brackets from single statement type categories
#at the present moment, the regex here is not currently used, but I have chosen to keep it in as a reference to accepted formate. 

DELIMITER = {"(", ")", ";","{","}"} #statement terminator

COMMENT = r"//.*" #comments in form // (removed $)

OP = {"=", "+", "-", "/", "*", "!", "<", ">"}#assignment, arithmatic, and comparison (does NOT include the second half of != and ==. this is checked in the lexer)

IDENT = r"[a-zA-Z_][a-zA-Z0-9_]*" #starts with letter or underscore, followed by any quanity of letters, digits, and underscores
                                #removed $

KEYWORD = {"if", "while", "else", "let"}  

NUMBER = r"[0-9]+(\.[0-9]+)?" 

###################  ERRORS/FLAG TYPES  ###################

EOF = "EOF" #end of file

ERROR = "ERROR" # Non-recognized character

############  CLASSES  #####################

class Token:
    #update note: added extra underscore to init correctly

    def __init__(self, type, lexeme, line, col, message=""):
        self.type = type
        self.lexeme = lexeme
        self.line = line
        self.col = col
        self.message = message #default ""

    #initializes all traits to token item

    def __str__(self):
        return f"{self.type}({self.lexeme}) @{self.line}:{self.col} {self.message}" 
    #produces the intended format for each token TYPE(input) @line:col


class Lexer:
    def __init__(self, source):
        self.source = source
        self.pos = 0 #position
        self.line = 1 #starts on 1:1 always
        self.col = 1
        if source:
            self.char = source[0]
        else:
            self.char = None #prevents empty input, needs testing and unsure if needed


    def step(self): #moves forward one char

        if self.char == "\n": #checks if new line (resets col value to start of line)
            self.line += 1
            self.col = 1
        else:
            self.col += 1 #if not a new line, add to col (steps forward)

        #next char
        self.pos += 1
        if self.pos < len(self.source): #while within input
            self.char = self.source[self.pos] #indexes input for current character
        else:
            self.char = None # could be used for end of file handling


    def scan_words(self):
        start_line = self.line
        start_col = self.col #used for token 
        holder = "" #holds lexem 

        if self.char.isalpha() or self.char == "_": #built in py functions
            holder += self.char
            self.step()
        
        while self.char is not None and (self.char.isalnum() or self.char == "_"):
            holder += self.char
            self.step()

        if holder in KEYWORD:
            type = "KEYWORD"
            
        else:
            type = "IDENT"

        return Token(type, holder, start_line, start_col)
        

    def scan_num(self):
        start_line = self.line
        start_col = self.col #used for token 
        holder = "" #holds lexem 

        if self.char.isdigit():
            holder += self.char
            self.step()
        
        while self.char is not None and (self.char.isdigit()):
                holder += self.char
                self.step()

        if self.char == ".":
            holder += "." #check if malformed
            if self.pos + 1 < len(self.source) and self.source[self.pos + 1].isdigit():
                self.step()
                while self.char is not None and (self.char.isdigit()):
                    holder += self.char
                    self.step()
            else:
                return Token("ERROR", holder, start_line, start_col, "malformed number: '.' must be followed by a digit")

        return Token("NUMBER", holder, start_line, start_col)

    def scan_op_and_comment(self):
        start_line = self.line
        start_col = self.col #used for token 
        holder = "" #holds lexem 
        if self.char in OP:
            holder+=self.char

            #Check if it a comment before continuing
            if self.char == "/":
                self.step()
                if self.char == "/":
                    holder += "/"
                    self.step()
                    while self.char is not None and self.char != "\n": #fill out the rest of the comment
                        holder += self.char
                        self.step()
                    return Token("COMMENT", holder, start_line, start_col)      
                else: 
                    return Token("OP", holder, start_line, start_col) #if just division, return this correctly

            #Check if it is a 2 char operator          
            elif self.char == "=" :
                self.step()
                if self.char == "=": #check if next char is = for ==
                    holder += "="
                    self.step()
            elif self.char == "!":
                self.step()
                if self.char == "=": #check if next char is an = for !=
                    holder += "="
                    self.step()
                else:
                    return Token("ERROR", holder, start_line, start_col, "unexpected character: ! must be followed by = to be recognized as an operator")
            else:
                self.step()

        return Token("OP", holder, start_line, start_col)

    def scan_delim(self):
        start_line = self.line
        start_col = self.col #used for token 
        holder = "" #holds lexem 
        if self.char in DELIMITER:
            holder = self.char
            self.step()

        return Token("DELIMITER", holder, start_line, start_col)

    def error(self):
        start_line = self.line
        start_col = self.col #used for token 
        return Token("ERROR", self.char, start_line, start_col, ("unexpected character: "+ self.char))

    def endoffile(self):
        start_line = self.line
        start_col = self.col
        return Token("EOF","", start_line, start_col)

#most functions contain additional checks that are already verified within the final function
#I chose to leave these for this first version as an additonal backup check that can we utilized later. 

#this function checks the entire input and compiles all the tokens
    def scan_tokens(self):
        #holder for tokens
        tokens = []

        while self.char is not None: #if there are characters
            if self.char.isspace():
                self.step()
            elif self.char.isalpha() or self.char == "_":
                tokens.append(self.scan_words())
            elif self.char.isdigit():
                tokens.append(self.scan_num())
            elif self.char in OP:
                tokens.append(self.scan_op_and_comment())
            elif self.char in DELIMITER:
                tokens.append(self.scan_delim())
            else:
                tokens.append(self.error())
                self.step() #if error, report using function and move forward

        tokens.append(self.endoffile()) #adds end of file flag to end of output

        return tokens #returns the collection of tokens
    

        

#running your input:

def run():
    user_input = str(input("Enter input to be tokenized: "))
    tokens = Lexer(user_input).scan_tokens()
    for token in tokens:
        print(token)

if __name__ == '__main__':
    print(run())
# 
# run(user_input)
