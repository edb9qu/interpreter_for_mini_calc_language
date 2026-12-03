#Env is the eviornment component of the interpreter
#structure/base taken from given outline in assignment

#my scope is static
class Env:
    def __init__(self, parent=None):
        self.vars = {}          #holds the variables within the scope
        self.parent = parent    #this  determines the variables they can access. ex global

    def define(self, name, value):   # bind in THIS scope
        self.vars[name] = value     #

    #to fix the issue described in the module 7 feedback, I have added an assign function
    def assign(self, name, value):
        if name in self.vars:
            self.vars[name] = value
        elif self.parent:
            self.parent.assign(name, value)
        else:
            self.vars[name] = value

    def lookup(self, name):          # walk outward
        if name in self.vars:
            return self.vars[name]
        if self.parent:
            return self.parent.lookup(name)
        raise NameError(f"undefined variable: {name}") #catches if a variable is being used without an assigned value 

    def have_child(self):           #congrats on becoming a parent! this just creates a new child env
        return Env(parent=self)     #declaring yourself a parent! 
        #this just builds a new env obj using the current as its parent. this is important for inner scopes (but it is static, not dynamic)


