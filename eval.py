#Eval is the evalutation component of the interpreter

# adapted from the assignment instructions
#like my other components, dividers with headers are included for readability and to avoid confusion while working on this code
# since left and right were used in the example given, my previous names will be adjusted: value 1 will be left and value 2 is right

def eval(node, env): #added the local scope to account for shadowing

#******** Values ******************************
#updated with a float contingency for decimals

    if node["type"] == 'num':  #individual number "isNumber"
        if "." in node["value"]:
            return float(node["value"])
        else:
             return int(node["value"])

    if node["type"]=='ident': #name func, look for var val
        return env.lookup(node["value"])#value = ident name
    

#***** Operations *******************************

    if node["type"] == 'binary_op':    #""
        left = eval(node["value 1"], env)
        right = eval(node["value 2"], env)
        operator = node["operator"]
        if operator == '+':
            return left + right
        elif operator == '-':
            return left - right # this might need an exception catch
        elif operator == "*":
            return left * right
        elif operator == "/":

            if right == 0:
                raise RuntimeError("Cannot divide by 0")
            else:
                return left / right
        else:
            raise ValueError('Unrecognized operator')

    if node["type"] == "comparison":
        left = eval(node["value 1"], env)
        right = eval(node["value 2"], env)
        operator = node["operator"]

        if operator == ">":
            return left > right
        elif operator == "<":
            return left < right
        elif operator == "==":
            return left == right
        elif operator == "!=":
            return left != right
        else:
            raise ValueError(f"Unrecognized comparison: {operator}")

    if node["type"] == "assignment":
        name = node["identifier"]["value"]
        value = eval(node["expression"], env)
        #changed from define to assign 
        #env.assign(name, value)
        #changed to account for scope shadowing

        env.assign(name, value)

        return value
    
#***** Logic Loops ********************************************

    #added node blocks
    if node["type"] == "block":
        child_env = env.have_child()
        for statement in node["statements"]:
            eval(statement, child_env)
        return None
    
    if node["type"] == "if":
        condition = eval(node["condition"], env)
        if condition:
            # child_env = env.have_child()
            eval(node["consequence"], env)
        #check if there is an else to evaluate
        elif "else" in node:
            # child_env = env.have_child()
            eval(node["else"], env)
    
    if node["type"] == "while":
        while eval(node["condition"],env):
            eval(node["consequence"],env)

    if node["type"] == "declaration": #added for let
        name = node["identifier"]["value"]
        value = eval(node["expression"], env)
        env.define(name, value)

        return value

#****** Ignoring comments ***********************************

    if node["type"] == "comment":
        return None #still ignoring

