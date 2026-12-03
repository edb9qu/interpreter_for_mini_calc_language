#dev note: to improve readability of the Parser class functions
# pound symbol lines seperate "main" functions into sections specified by the header within the symbols
# forward slash symbol lines specify subsections 
# period symbol lines serve as "nametags" for sections that may be more difficult to recognize/differentiate at a glance

from lexer import Lexer 

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens #intake the given tokens
        self.pos = 0 #start at first token (0)

########## Main parser fuctions ########################
    def current_token(self): #identify token at current position in lexeme
        return self.tokens[self.pos]
    
    def step(self):
        self.pos += 1

    def parse(self): #runs the parser (may be used later to more easily work with the data returned by parse_program)
         return self.parse_program()

    def parse_program(self):    #Note: old version had issue and was mixed up with parse_assignment & it was only handling 1 item
        statements = [] #fill with statements given
    #while the program has not hit the end of file
        while self.current_token().type != "EOF": #note: cannot be replaced with token = self.current_token()
            statements.append(self.parse_statement())
    #error if no statements. must have 1!
        if not statements:
            raise SyntaxError("Uh oh! Program must contain at least one statement to be parsed.") 
        return statements

#////////////// Error prevention //////////////////////
    def expect(self, token_type, lexeme=None):
            #token = self.current_token() #there may be a way to add this at the begining // dev note: nope! this messes up the later things
            token = self.current_token()

            if token.type != token_type:
                raise SyntaxError(
                    f"{token_type} expected, got {token.type} at {token.line}:{token.col}")

            if lexeme is not None and token.lexeme != lexeme:
                raise SyntaxError(f"'{lexeme}' expected, got '{token.lexeme}' at {token.line}:{token.col}")

            self.step()
            return token
 
    
    
######################  Grammar Functions ################################# (see grammar.ebnf for details)

    def parse_statement(self):
        # token = self.current_token()
        if self.current_token().type == "IDENT": #this loop does not need to first find keyword since our lexer finds them
            return self.parse_assignment()
    #if and while loops
        elif self.current_token().type == "KEYWORD" and self.current_token().lexeme == "if": #do not need else because else should only be paired with an if
            return self.parse_if()
        elif self.current_token().type == "KEYWORD" and self.current_token().lexeme == "while":
            return self.parse_while()
        elif (self.current_token().type == "DELIMITER" and self.current_token().lexeme == "{"):
            return self.parse_block()
        elif self.current_token().type == "KEYWORD" and self.current_token().lexeme == "let":
            return self.parse_declaration()
        elif self.current_token().type == "COMMENT":
            return self.catch_comment()
    #Oops! something went wrong:
        else:
            raise SyntaxError(f"Unexpected token '{self.current_token().lexeme}' at '{self.current_token().line}':'{self.current_token().col}'")

    def parse_assignment(self):
        identifier = self.expect("IDENT")
        self.expect("OP", "=")
        expression = self.parse_expression()
        self.expect("DELIMITER", ";")
        return {
            "type": "assignment",
            "children": [
                {"type": "ident", "value": identifier.lexeme},
                {"type": "op", "value": "="},
                expression,
                {"type": "delimiter", "value": ";"}
            ]
        }

    def catch_comment(self):
        self.step()
        return {
            "type": "comment",
        }        

#////////// Arithmatic Ops ////////////////////////////////////

#.............Add & Sub ('Expression').......................

    def parse_expression(self): 
        val_1 = self.parse_term() #rectified issue: expression -> term -> factor. they cannot both go to factor
        #token = self.current_token() # dev note: change everywhere // dev note 2: DO NOT! it interupts the other processes
        while (self.current_token().type == "OP" and self.current_token().lexeme in ("+", "-")): 
            operator = self.current_token().lexeme #added lexeme to ensure token isnt printed in whole
            self.step()
            val_2 = self.parse_term()
            val_1 = {
                "type": "E", #might remove
                #added children for tree
                "children": [val_1, {"type": "op", "value": operator}, val_2] #itself and val 2
                }
        return val_1

#............Multi & Div (term) ......................

    def parse_term(self): #needs to be seperate from parse expression because it should be done first
        val_1 = self.parse_factor()
        # token = self.current_token() this does not wrok as intended
        while (self.current_token().type == "OP" and self.current_token().lexeme in ("*", "/")): 
            operator = self.current_token().lexeme
            self.step()
            val_2 = self.parse_factor()
            val_1 = {
                "type": "T", #might remove
                #added children for tree
                "children": [val_1, {"type": "op", "value": operator}, val_2] #itself and val 2
                }
        return val_1
    

    def parse_factor(self):
        token = self.current_token()
        if token.type == "NUMBER":
            self.step()
            return {            #changed for nodes on tree
            "type": "F",
            "children": [{"type": "num","value": token.lexeme}]
        }
        elif token.type == "IDENT":
            self.step()
            return {            #changed for nodes on tree
            "type": "F",
            "children": [{"type": "ident","value": token.lexeme}]
        }
        elif token.type == "DELIMITER" and token.lexeme == "(":
            self.step()
            expression = self.parse_expression() # this looks through the expression following
            self.expect("DELIMITER", ")")
            return {            #changed for nodes on tree
            "type": "F",
            "children": [expression,{"type": "delimiter", "value": "("}, {"type": "delimiter", "value": ")"},]
        }
    #error!
        else:
            raise SyntaxError(f"Unexpected token: {self.current_token().lexeme} at {self.current_token().line}:{self.current_token().col}")


    # def add_open_paren(self):
    #     print("hi")
    #     return {
    #         "type": "delimiter",
    #         "value":"("
    #     }

    # def add_closed_paren(self):
    #     return {
    #         "type": "delimiter",
    #         "value":")"
    #     }

# /////////// Conditions  /////////////////////////////
    def parse_condition(self):
        val_1 = self.parse_expression()
        op = self.current_token()
        if op.type != "OP" or op.lexeme not in ("<", ">", "==", "!="): #unsure if need the second condition
            raise SyntaxError(f"Comparison operator expected, got {op.lexeme}")

        self.step() 
        val_2 = self.parse_expression() #go through rest before working back upwards
        return {
        "type": "condition",
        "children": [
            val_1,
            {"type": "op", "value": op.lexeme},
            val_2
        ]
    }

#//////// Logic Statements ////////////////////

    def parse_while(self):
        self.expect("KEYWORD", "while")
    #ensure condition has been specified after while keyword within parenthesis afterwards
        self.expect("DELIMITER", "(")       # (
        condition = self.parse_condition()  # condition
        self.expect("DELIMITER", ")")
        statement = self.parse_statement()

        return {
            "type": "while",
            "children": [{"type": "delimiter", "value": "("},condition,{"type": "delimiter", "value": ")"}, statement]
        }
        # return {
        #     "type": "while",
        #     "condition": condition,
        #     "statement": statement
        # }

    def parse_if(self):
        self.expect("KEYWORD", "if")
    #ensure condition has been specified  within parenthesis aftwards
        self.expect("DELIMITER", "(")       #(
        condition = self.parse_condition()  # condition
        self.expect("DELIMITER", ")")       # )
        consequence = self.parse_block()

    #else (this additional condition is optional of course)
        else_alternative = None #default, unless!
        if self.current_token().type == "KEYWORD" and self.current_token().lexeme == "else":
            self.step()
            else_alternative = self.parse_block()
        children = [{"type": "delimiter", "value": "("}, condition, {"type": "delimiter", "value": ")"}, consequence]
        if else_alternative is not None:
            children.append(else_alternative) #if else, add it
        return {
        "type": "if",
        "children": children
    }
        
        #     "type": "if",
        #     "condition": condition,
        #     "statement": statement,
        #     "else-statement": else_alternative
        # }
    
    def parse_block(self): #this had to be added so multiple statements could be included in if statements
        self.expect("DELIMITER", "{")
        statements = []

        while not (self.current_token().type == "DELIMITER" and self.current_token().lexeme == "}"):
            statements.append(self.parse_statement())

        self.expect("DELIMITER", "}")

        return {
            "type": "block",
            "statements": statements
        }

    def parse_declaration(self):
        self.expect("KEYWORD", "let") #added let for scope purposes
        identifier = self.current_token()
        self.expect("IDENT", identifier.lexeme) #note: does nto work with just parse statement. 
        self.expect("OP", "=")
        expression = self.parse_expression()
        self.expect("DELIMITER", ";")
        return {
            "type": "declaration",
            "children": [
                {"type": "ident", "value": identifier.lexeme},
                {"type": "op","value": "="},
                expression
            ]
        }

############ TREE CReATION ################################

#/////////// Parse Tree ////////////////////////////////////
    def parse_tree(self, node, indent="", bottom=True, start=True): 
        if bottom:
            branch = "└── " #symbols copied from assignment example
        else:
            branch = "├── "
        if start == True: #start is used on first element only so it doesnt have the L shape
            branch = "   " #3 spaces 
        #values (variables, numbers, ect)
        if node["type"] == "num" or node["type"] == "ident":
            print(indent + branch + str(node["value"]))
        #operators 
        elif node["type"] == "op":
            print(indent + branch + str(node["value"]))
        #conditions
        elif node["type"] == "delimiter":
            print(indent + branch + str(node["value"]))
        elif node["type"] == "comment":
            print("") #if comment just ignore
        else:
            print(indent + branch + str(node["type"])) 

        children = node.get("children", []) #this utilizes the children built within the parse functions

        #checking if it needs a stem
        if bottom:
            indent_or_stem = indent + "    "
        else:
            indent_or_stem = indent + "│  "

        for i, child in enumerate(children):
            self.parse_tree( #this runs the program again on the children
                child,
                indent_or_stem,
                i == len(children) - 1, #bool for bottom, this will evaluate to true if it is the last child
                start = False
            )



#////// /////// AST //////////////////////////////////////////

    def build_ast(self, node):
        # print("TREE IS BUILDING: test", node)
        node_type = node["type"]

    #values (Numbers + Identifiers)
        if node_type == "num":
            return {"type": "num", "value": node["value"]}
        elif node_type == "ident":
            return {"type": "ident", "value": node["value"]}

    # ops, Expressions, Binary ops
        elif node_type == "op":
            return node["value"]

        elif node_type == "F":
            return self.build_ast(node["children"][0])

        elif node_type in ("E", "T"):
            children = node["children"]
            return {
                "type": "binary_op", #used in the rendering function below
                "value 1": self.build_ast(children[0]),
                "operator": children[1]["value"],
                "value 2": self.build_ast(children[2])}

    # assignment, conditions, loops and logic
        elif node_type == "assignment":
            return {
                "type": "assignment",
                "identifier": self.build_ast(node["children"][0]),
                "expression": self.build_ast(node["children"][2])} #THIS MUST BE 2 BECAUSE OF THE NEW CHILD ADDED FOR PARSE TREE

        elif node_type == "condition":
            children = node["children"]
            return {
                "type": "comparison",
                "value 1": self.build_ast(children[0]),
                "operator": children[1]["value"],
                "value 2": self.build_ast(children[2])}

        elif node_type == "if":
            children = node["children"]
            result = {
                "type": "if",
                "condition": self.build_ast(children[1]),# was 0 and 2
                "consequence": self.build_ast(children[3])}
            
            if len(children) == 5:
                result["else"] = self.build_ast(children[4])
            return result

        elif node_type == "while":
            children = node["children"]
            return {
                "type": "while",
                "condition": self.build_ast(children[1]),
                "consequence": self.build_ast(children[3])}
        elif node_type == "block":
            return {
                "type": "block",
                "statements": [self.build_ast(statement) for statement in node["statements"]]
            }
        elif node_type == "declaration":
            return {
                "type": "declaration",
                "identifier": self.build_ast(node["children"][0]),
                "expression": self.build_ast(node["children"][2])
            }
        elif node_type == "comment":
            return {"type": "comment"}

        #error just in case 
        else:
            raise ValueError(f"Something went wrong! Found unknown tree node type: {node_type}")


    
    def print_ast(self, node, indent="", bottom=True, start=True):
        # print("printing")
        if bottom:
            branch = "└── " #bottom of branches
        else:
            branch = "├── "
        if start:
            branch = "    " #this space is so the top is lined up

        if node["type"] in ("num", "ident"):
            print(indent + branch + str(node["value"]))

        elif node["type"] in ("binary_op", "comparison"):
            print(indent + branch + str(node["operator"]))

        elif node["type"] == "assignment":
            print(indent + branch + "=")

        elif node["type"] == "comment":
            print("")
        else:
            print(indent + branch + node["type"])

    #children stuff:
        node_type = node["type"]

        if node_type == "if":
            children = [node["condition"], node["consequence"]]
            if "else" in node:
                children.append(node["else"])

        elif node_type == "while":
            children = [node["condition"], node["consequence"]]

        elif node_type == "assignment":
            children = [node["identifier"], node["expression"]]

        elif node_type in ("binary_op", "comparison"):
            children = [node["value 1"], node["value 2"]]
        elif node_type == "block":
            children = node["statements"]
        else:
            children = []

        #  the branch lines throuhg the tree (behind the nodes in the terminal)
        if bottom:
            indent_or_stem = indent + "    "
        else:
            indent_or_stem = indent + "│   "

        for i, child in enumerate(children):
            self.print_ast(
                child,
                indent_or_stem,
                i == len(children) - 1, #bool ! check for bottom to avoid extra line
                False #it is not the top value (which is only true on the very first loop of this)
                )