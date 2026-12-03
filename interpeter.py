
#this the interpreter function, incorporating all parts of the project: lexer, parser, and the components of the interpreter
#this interpreter is intended for a basic language that can be used as an expression calculator
#to see the accepted grammar for this language, please read grammar.ebnf
#to test using the given test cases, use interpreter_test.py
#to evaluate your input using this interpreter, put your input into a txt file.
#Position this text file within the same folder as interpreter.py, as well as the accompanying python files (parser.py, lexer.py, eval.py and env.py). 
# cd into this umbrella folder, then, in the terminal, type either:
# "& [your python.exe path] .\interpreter.py .\[your txt file name]" to run interpreter using your systems full Python executable path (Windows)
# or "python interpreter.py [your txt filename]" if Python is configured in PATH


from lexer import Lexer
from parser import Parser
from eval import eval
from env import Env
import sys #for file opening



def interpreter(filename): #put as function so it can be resused, takes in filename
    #first, lexer to collects tokens from program

    with open(filename, "r") as file:
        program = file.read()
    lexer = Lexer(program)
    tokens = lexer.scan_tokens()

    #then, parser is run on the tokens, and produces the collection of statments using the same method 
    #used to create the AST (pre printing)
    try:
        parser = Parser(tokens)
        tree = parser.parse_program()
        ast = [parser.build_ast(statement) for statement in tree]
                #establish enviornment using env then use it to evaluate the programs

        #moved inside the try loop in order to add additonal checks for the parser errors
        env = Env()

        for statement in ast:
            try:
                eval(statement, env)
            
            except RuntimeError as e:
                print(f"Runtime error: {e}")

            except NameError as n:
                print(f"Name error: {n}")

            except ValueError as v:
                print(f"Value error: {v}")

            except SyntaxError as s:
                print(f"Syntax error: {s}")

        print(env.vars)

        #parser error exceptions
    except SyntaxError as s:
        print(f"Syntax error: {s}")
    except ValueError as v:
        print(f"Value error: {v}")


#this is so it can be run in terminal, whiel still left as a function for importing. 
if __name__ == "__main__":
    interpreter(sys.argv[1])

