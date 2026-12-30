
# parser: string -> (sexp, rest) | None

class SchemeCons:
    def __init__(self, car, cdr):
        self.car = car
        self.cdr = cdr
    def __repr__(self):
        return f"({self.car} . {self.cdr})"

class SchemeNil:
    def __repr__(self):
        return "nil"

def cons(car, cdr):
    return SchemeCons(car, cdr)
def car(cons_cell):
    return cons_cell.car
def cdr(cons_cell):
    return cons_cell.cdr
nil = SchemeNil()

def read_symbol(string):
    digits = "1234567890"
    alpha = "abcdefghijklmnopqrstuvwxyz"
    valid_symbol_chars = digits + alpha + "!$%&*/:<=>?^_~+-."
    symbol = ''.join(takewhile(lambda x: x in valid_symbol_chars, string))
    if symbol:
        return symbol, string[len(symbol):]
    else:
        return None, string

def read_sexp(string):
    if not string:
        return SchemeNil, string
    if string[0].isspace():
        return read_sexp(string[1:])
    symbol, rest = read_symbol(string)
    if symbol:
        return symbol, rest
    if string[0] == '(':
        sexps, rest = read_sexps(string[1:])
        if rest and rest[0] == ')':
            return sexps, rest[1:]
        else:
            raise Exception("No closing bracket")
    return None, string
    
def read_sexps(string):
    if not string:
        return nil, string
    sexp, rest = read_sexp(string)
    if sexp == None:
        return nil, rest
    sexps, rest = read_sexps(rest)
    return cons(sexp, sexps), rest
    

print(read_symbol('apple banana carrot'))