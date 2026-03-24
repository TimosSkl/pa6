class IRDecl:

    def __init__(self, varname):
        self.varname = varname


    def __str__(self):
        return f"decl {self.varname}"
    

class IRPrint:

    def __init__(self, varname):
        self.varname = varname

    def __str__(self):
        return f"print {self.varname}"
    
class IRBinOp:

    def __init__(self, result, left, op, right):
        
        self.result = result 
        self.left = left
        self.right = right 
        self.op = op

    def __str__(self):
        
        return f"{self.result} = {self.left} {self.op} {self.right}"
    

class IRAssign:

    def __init__(self, final, result):

        self.final = final
        self.result = result

    def __str__(self):
        
        return f"{self.final} = {self.result}"
