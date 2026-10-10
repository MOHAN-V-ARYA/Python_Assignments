def casechange(mohan):
    def innnerfun():
        return mohan().upper()
    return innnerfun
    
@casechange
def msg():
    return "Hello Mohan V Arya"

print(msg())