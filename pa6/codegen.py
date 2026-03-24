from acdcast import *

class InstructionList:

    def __init__(self):

        self.instructions = []

    def append(self, instruction: str):

        self.instructions.append(instruction)

    def extend(self, newinstructions: "InstructionList"):
        
        self.instructions.extend(newinstructions.instructions)

    def __iter__(self):
        return iter(self.instructions)




def codegenerator(program: list[ASTNode]) -> InstructionList:

    code = InstructionList()

    for statement in program:

        newcode = stmtcodegen(statement)
        code.extend(newcode)

    return code
    

def stmtcodegen(statement: ASTNode) -> InstructionList:

    code = InstructionList()

    if isinstance(statement, IntDclNode):

        pass


    if isinstance(statement, IntLitNode):

        code.append(str(statement.value))


    if isinstance(statement, VarRefNode):

        code.append(f"l{statement.varname}")
    
    if isinstance(statement, PrintNode):

        code.append(f"l{statement.varname}")
        code.append("p")

    
    if isinstance(statement, AssignNode):
        
        code.extend(stmtcodegen(statement.expr))
        
        code.append(f"s{statement.varname}")
    

    if isinstance(statement, BinOpNode):

        code.extend(stmtcodegen(statement.left))
        code.extend(stmtcodegen(statement.right))
        
        code.append(statement.optype.value)

    # Should never get here
    return code
