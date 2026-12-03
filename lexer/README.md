## FINAL INTERPRETER 
The README.md has been updated since the milestone to reflect the complete interpreter.

### Scope
The scope of this language is static.

### Running tests
Tests can be run by running interpreter_test.py. This uses interpreter() from interpreter.py which implements all other components of this project.
To run this file, ensure the desired test txt files are in the same folder as interpreter_test.py, as well as interpreter.py, parser.py, eval.py, env.py, and lexer.py
In the terminal, navigate to this folder, and run either of these commands:
"& [your python.exe path] .\interpreter_test.py " to run the test using your systems full Python executable path (Windows)
or "python interpreter_test.py" if Python is configured in PATH. 
Provided are 6 example programs to demonstrate behavior of project. To see expected outputs with a short behavior comment, see interpreter_test_transcript.txt
Additionally included are the 5 practice problems provided, reformated to match the syntax of my language. 

### Using Interpreter
To run the interpreter on new input, put the desired input into a txt file.
Position this text file within the same folder as interpreter.py, as well as the accompanying python files (parser.py, lexer.py, eval.py and env.py). 
In the terminal, navigate to this folder, and run either of these commands:
"& [your python.exe path] .\interpreter.py .\[your txt file name]" to run interpreter using your systems full Python executable path (Windows)
or "python interpreter.py [your txt filename]" if Python is configured in PATH
interpreter() can also be used as a function in a new python file. Import the function, and pass in the file name you would like to interpret as an argument. Once again, ensure all specified files are within the folder. 

### Walkthough link
Included in comment on assignment.

Thank you very much.

## PHASE 2 PARSER

### Grammar
The grammar structures are published in EBNF form within the file grammar.ebnf. The grammar accepted by the parser includes:
program → statement+ // a prorgram to be parsed must have at least one statement

statement → assignment | if_statement | while_statement // a statement can be an assignment, an if statement, or a while loop. 

assignment → IDENT '=' expression ';' // assignments are an identifier set equal to an expression, and ended with a semicolon 

if_statement → 'if' '(' condition ')' statement | 'if' '(' condition ')' statement 'else' statement // an if statement is the keyword "if" followed by a condition within parenthesis, and a block of statements (to serve as a consequence of the condition being evaluated as true, "if...then..."). It can be optionally followed by an "else" keyword followed by another block, serving as the alternative consequence, if the condition is not true.

while_statement → 'while' '(' condition ')' statement // the keyword "while" followed by a condition within paranthesis, and a statement (as the consequence/action taking place while condition is true). The current grammar does not support multiple statements directly within a single loop body.

block → '{' statement+ '}' //one or more statements to be the consequence of an if or else statement

declaration → 'let' assignment // used for temporary variable definition within a child scope

condition → expression comparison expression // a condition is an expression, a comparison operator, and another expression 

comparison → '<' | '>' | '==' | '!=' // a comparison is an operator/operational symbol from the specified list

expression → term ( ('+' | '-') term )* // an expression is a term followed by any number of addition or subtraction operations, each comprised of an addition or subtraction operator and another term.

term → factor ( ('*' | '/') factor )* // a term is a factor followed by any number of multiplication or division operations, each comprised of an multiplication or division operator and another factor.

factor → NUMBER | IDENT | '(' expression ')' // a factor is an identifier, a number, or an expression contained within paranthesis

### Note on Ambiguity: Operator Precedence

One ambiguity I had to handle while defining and implementing my parser's grammar was how to interpret expressions containing multiple operators, particularly combinations of different operators, such as expressions containing both addition and multiplication. For example, a + b * c could be interpreted as either a + (b * c) or (a + b) * c. If a=2 and b=3 and c=4, the first version of the expression evaluates to 14, while the second evaluates to 20. 

I resolved this ambiguity by separating arithmetic operations into different grammar levels. My expression rule handles addition and subtraction, while the term rule handles multiplication and division. Finally, factor handles individual numbers, identifiers, and parenthesized expressions. This seperated structure establishes operator precedence because, within my parser code (parser.py), these rules are handled in a waterfall of stages. The function parse_expression() calls parse_term(), which calls parse_factor(). Multiplication and division are parsed before addition and subtraction. Therefore, the example of a + b * c would be interpreted as a + (b * c), which is the traditionally respected order of operations for mathematic equations. A trade-off of this resolution is that the grammar requires more rules, and separate parsing functions to handle, but doing so makes operator precedence unambiguious and easier to effectively implement for the purpose of a parser. The solution handles the order of operations abiguity effectively.


### Screenshot

Example Program and AST:

because of Canvas' upload system, the image file structure is disrupted. To correct this for the embed, please add both images to an "images" folder. Otherwise, you can view the images by opening parser-ast-output.png

![Screenshot (AST)](parser-ast-output.png)


## Link to Video Walkthrouhg
https://youtu.be/HAdridVxSTE


### Running the Parser and the Test Programs

To run the test programs provided as well as the malformed input, simply run testparser.py in your terminal.

To run the parser on any given input or implement its functionality in another fiel, import Lexer from lexer and Parser from parser. Then, run Lexer() on your program input, and use .scan_tokens() to get a token list from the tokenized output. Run Parser() on the list of tokens, then use .parse_program() to get the nodes for your trees. Loop through these nodes, running .parse_tree() or .build_ast() and .print_ast(ast) on them to return visualizations as desired. Here is the set up to parse programs, simply replace 'program' with your input. 

lexer = Lexer(program)
tokens = lexer.scan_tokens()
parser = Parser(tokens)
tree = parser.parse_program()
print("Parse Tree: ")
for statement in tree:
    parser.parse_tree(statement)
print("AST: ")
for statement in tree:
    ast = parser.build_ast(statement)
    parser.print_ast(ast)




---------------------------------------------------------------------------------------------------------------------------------------------------------------------

## PHASE 1 LEXER: Overview
This project is the first version of a lexer for an expression calculator. The lexer reads source string inputs and converts it into identified tokens. Each token contains a token type, the lexeme it refers to, and its position in the input (line and column). 

## Tokens
The lexer recognizes the following token types:

### DELIMITER 
Delimiters separate or group parts of an expression.
The delimiters recognized by this lexer are:
- ( 
- )
- ;
- {
- }

Example: ";"

### COMMENT
Comments recognized by this lexer begin with // and continue until the end of the file/program.
Comments are recognized by the lexer so that they can be handled separately from the rest of the input. Identifying comments is done alongside operators, as they both utilize "/".

Example: "// What is this used for?"

### OP 
OP is short for Operators. They include symbols used to perform operations, assignment, and comparisons. The operators this lexer recognizes are:
- =
- == (not included in the list of identified symbols, but is indentified by the functions of the lexer)
- +
- -
- *
- /
- != (not included in the list of identified symbols, but is indentified by the functions of the lexer)
- <
- >

Example:">"

### IDENT 
IDENT is short for Identifiers. Identifiers are names made up of letters, numbers, and underscores. They must begin with a letter or underscore.

Example: "Hey_man2"

### KEYWORD 
Keywords are words with a specific meaning in the language, and are recognized seperately from identifiers. When a word is found, the lexer first determines if it is a keyword, as they should be treated differently than names. This lexer recognizes:
- if
- while
- else
- let

Example: "else"

### NUMBER 

Numbers consist of one or more numerical digits and optionally contain a decimal followed by additional digits. Numbers preceeded by 0s are valid, as the extra zeros do not affect the value for arithmetic evaluation. On the other hand, decimals must be followed by numbers, as a period is not traditionally considered as part of a number otherwise. 

Example: "123.1"

### EOF
EOF stands for End of File. This denotes the end of an input. All inputs should end with an EOF token.

### ERROR
Error is the type assigned to portions of the input containing unrecognized symbols such as "&" or "@". These unrecognized characters are reported as error tokens before the lexer moves on. This avoids unnessesary crashes, while still pointing out the invalid portions of the input.
Example: "?"


## Running Tests 
In addition to lexer.py, this project contains a test file called test.py. Make sure both files are in the same directory, then run test.py in the terminal (ex. "python test.py", or "& (python path) (test.py file path)"). Running this file builds lexer objects using the array of input strings given at the start of the file. It then prints the tokens produced by the lexer, each preceded by its test number, and the category of input (there is one input list containing all error-free outputs, and one with strings containign errors.) These inputs are accompanied by a comment containing their expected output.

## Running and Tokenizing Your Input with Lexer.py

To run the lexer on your input, run lexer.py followed by "run" (example, "lexer.py run") in your terminal. This will run the "run" function.  You will then be prompted in the terminal to input a string. Once you have done so, press enter, and lexer.py will tokenize and print the each of the tokens within the terminal. 

## Screenshots

Example Output:

because of Canvas' upload system, the image file structure is disrupted. To correct this for the embed, please add both images to an "images" folder. Otherwise, you can view the images by opening outputexample.png and malformedinput.png

![Screenshot (valid)](images/outputexample.png)

Example Output with Malformed Input
![Screenshot (malformed)](images/malformedinput.png)

## Link to Video 
https://youtu.be/LLqzF2tUWy8 

## Note

Many of the functions and types have additional information like additional checks or regular expressions. These are not always being used at the moment, but were used throughout development and have been left in for reference and for the benefit of the upcoming additions in the next project phase.







### sources
https://www.pythonkitchen.com/building-a-lexer-in-python-tutorial/ - used as a reference example

https://realpython.com/ref/stdlib/re/ - reference for python re library syntax

https://codybrunner.com/articles/2026/writing-a-lexer/ - additional reading 

https://www.abstractsyntaxseed.com/blog/lexer/introduction - additional reading 

https://realpython.com/python-bnf-notation/ - additional reading

https://dhparser.readthedocs.io/en/v1.9.1/manuals/01_EBNF-grammars.html - additional reading on structure grammar

https://blog.miguelgrinberg.com/post/building-a-toy-programming-language-in-python-part-2 - additional python parser information

https://www.w3schools.com/python/ref_func_isinstance.asp - isinstance info

https://xmonader.github.io/letsbuildacompiler-pretty/tutor06_booleanexpressions.html - tree documentation

https://vallentin.dev/blog/post/pretty-print-tree-in-python - parse tree example

https://dev.to/frederikgramkortegaard/writing-your-first-compiler-part-5-building-our-parser-1h2b - parser example 

https://docs.python.org/3/tutorial/errors.html - python error handling

https://pythonnumericalmethods.studentorg.berkeley.edu/notebooks/chapter10.03-Try-Except.html - exception writing

https://www.geeksforgeeks.org/dsa/static-and-dynamic-scoping/ - Static Scoping 

https://bguppl.github.io/interpreters/class_material/2.5OperationalSemantics.html - operational semantic models