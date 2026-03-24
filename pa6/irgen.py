
from acdcast import *
from ir import *


def irgenerator(program):

    code = []
    temps= TempCount()

    for statement in program:

        stmtirgen(statement, code, temps)

    return code

def stmtirgen(statement, code, temps):
    if isinstance(statement, IntDclNode):
        code.append(IRDecl(statement.varname))
        return 

    if isinstance(statement, PrintNode):
        code.append(IRPrint(statement.varname))
        return 
    
    if isinstance(statement, AssignNode):

        result = exprirgen(statement.expr, code, temps)
       
        code.append(IRAssign(statement.varname, result))

        return 
    
    return code


class TempCount:

    def __init__(self):

        self.count = 0

    def inc(self):

        self.count+=1

        return f"t{self.count}"
    
def exprirgen(expr, code, temps):

    if isinstance(expr, IntLitNode):
        
        return str(expr.value)
    
    if isinstance(expr, VarRefNode):

        return str(expr.varname)
    
    if isinstance(expr, BinOpNode):

        left = exprirgen(expr.left, code, temps)
        right = exprirgen(expr.right, code, temps)
        
        t=temps.inc()
        op= expr.optype. value

        code.append(IRBinOp(t, left, op, right ))

        return t
    
    return code


