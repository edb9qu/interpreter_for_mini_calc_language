#Welcome tester! This is the test for the parser. Run this file to see how the parser can be run

from lexer import Lexer
from parser import Parser

#Here are my example trees. Run these inputs to see the trees they make!
    #these 5 example programs show a variety of complexity within the parser:
programs = [ 
        
        "x = 1; //hey;",            #assignment with comment
        "monster = 10;",            #a single assignment
        "x = 2 + 1;",               #an assignment to an expression
        "total = 2 + 5 * 3;",       #an assignment to an expression and term
        "result = (10 + 5) / 3;",   #an assignment to an expression and term with specific priority
        "if (baby == 1) mom = 2;",   #an if statement with it's condition and consequence
        "while (x == 1) if (baby == 1) help = 1;", #while, and secondary condition
        ]
def test_trees(programs):

    # simply run the file to see the trees for the programs!
    counter = 0
    for program in programs:
        counter += 1
        print("Program " + str(counter) + ": " + program)
        lexer = Lexer(program)
        tokens = lexer.scan_tokens()
        parser = Parser(tokens)
        try:
            tree = parser.parse_program()
            print("Parse Tree: ")
            for statement in tree:
                parser.parse_tree(statement)
            print("AST: ")
            for statement in tree:
                ast = parser.build_ast(statement)
                parser.print_ast(ast)
        except SyntaxError as error:
            print(error)

    # This is the rejected lexeme. 
def rej_test():
    rejlexer = Lexer("Donut")
    rejtokens = rejlexer.scan_tokens()
    rejparser = Parser(rejtokens)
    try:
        rejtree = rejparser.parse_program()
        print("Malformed input result:")
        print("Parse Tree: ")
        for statement in rejtree:
            rejparser.parse_tree(statement)
        print("AST: ")
        for statement in rejtree:
            rejast = rejparser.build_ast(statement)
            rejparser.print_ast(rejast)
    except SyntaxError as error:
        print(error)

rej_test()

test_trees(programs)