from inspect import signature, Parameter
from math import floor, ceil
from functools import reduce, partial
from decimal import Decimal, getcontext
import operator

class SchemeFunction:
    def __call__(self, interpreter, *args):
        raise NotImplementedError()
    def arity(self):
        raise NotImplementedError()

class Rule:
    def __init__(self, locals, patterns, body):
        self.patterns = patterns
        self.body = body

def curry_rule(interpreter, rule, arg):
    if rule.patterns == []:
        return interpreter.evaluate(rule.locals, rule.body)
    bindings = interpreter.deconstruct(rule.locals, rule.patterns[0], arg)
    if bindings == None:
        return None
    return Rule(rule.locals | bindings, rule.patterns[1:], rule.body)

class SchemeLambda(SchemeFunction):
    def __init__(self, locals, partial_arguments, rules):
        self.locals = locals
        self.partial_arguments = partial_arguments
        self.rules = rules
    def arity(self):
        return len(self.rules[0][0])
    def with_rule(self, patterns, body):
        if self.rules and len(patterns) != self.arity():
            raise ValueError('Arity mismatch')
        return SchemeLambda(self.locals, self.partial_arguments, self.rules + [[patterns, body]])
    def curry(arg):
        return SchemeLambda(self.locals, self.partial_arguments + [args],
            [[patterns[1:], body] for patterns, body in self.rules if interpreter.deconstruct(self.locals, patterns[0], arg) != None]
        )
    def __call__(self, interpreter, *args):
        args_needed = 0 < self.arity()
        if args and args_needed:
            return self.curry(args[0])(interpreter, *args[1:])
        if args_needed and not args:
            return self
        if not args_needed and args:
            return self(interpreter)(interpreter, *args)
        # for patterns, body in self.rules:
        #     bindings = [interpreter.deconstruct(self.locals, pattern, arg) for pattern, arg in zip(patterns, self.partial_arguments)]
        #     if all(binding != None for binding in bindings):
        #         return interpreter.evaluate(self.locals | reduce(operator.or_, bindings), body)
        for patterns, body in self.rules:
            if patterns == []:
                return interpreter.evaluate(self.locals | reduce(operator.or_, bindings), body)
        return schemeNil
    def __repr__(self):
        return f'#<{self.arity()}-ary lambda>'

class SchemePrimitive(SchemeFunction):
    def __init__(self, f):
        self.f = f
    
    def arity(self):
        for param in signature(self.f).parameters.values():
            if param.kind == Parameter.VAR_POSITIONAL or param.kind == Parameter.VAR_KEYWORD:
                return float('inf')
        return len(signature(self.f).parameters.values())
    
    def __call__(self, interpreter, *args):
        if len(args) < self.arity(): # curry
            return SchemePrimitive(partial(self.f, *args))
        if self.arity() < len(args): # re-apply
            exact_arguments = args[:self.arity()]
            excess_arguments = args[self.arity():]
            return self(interpreter, *exact_arguments)(interpreter, *excess_arguments)
        return self.f(*args)
    def __repr__(self):
        return '#<primitive>'

class SchemeCons:
    def __init__(self, car, cdr):
        self.car = car
        self.cdr = cdr
    def __eq__(self, other):
        if isinstance(other, SchemeCons):
            return self.car == other.car and self.cdr == other.cdr
        return False
    def __repr__(self):
        def proper_list(x):
            match x:
                case SchemeNil(): return []
                case SchemeCons(): return [x.car] + proper_list(x.cdr)
                case something_else: raise ValueError('Not a proper list')
        try:
            return f"[{' '.join(map(str, proper_list(self)))}]"
        except ValueError:
            return f"({self.car} . {self.cdr})"

class SchemeNil:
    def __repr__(self):
        return 'nil'
    def __eq__(self, value):
        return isinstance(value, SchemeNil)

class SchemeBoolean:
    def __init__(self, x):
        if isinstance(x, SchemeBoolean):
            self.state = x.state
        elif x:
            self.state = True
        else:
            self.state = False
    
    def __eq__(self, other):
        if isinstance(other, SchemeBoolean):
            return self.state == other.state
        return False

    def __bool__(self):
        return self.state

    def __repr__(self):
        if self.state:
            return 'true'
        else:
            return 'false'

class SchemeNumber:
    def __init__(self, value):
        self.value = Decimal(value) + 0
    
    def __float__(self):
        return float(self.value)

    def __eq__(self, other):
        if isinstance(other, SchemeNumber):
            return self.value == other.value
        return False
    
    def __ne__(self, other):
        if isinstance(other, SchemeNumber):
            return self.value != other.value
        return True
    
    def __lt__(self, other):
        return self.value < other.value
    def __le__(self, other):
        return self.value <= other.value
    def __gt__(self, other):
        return self.value > other.value
    def __ge__(self, other):
        return self <= other
    
    def __floor__(self):
        return SchemeNumber(floor(self.value))
    def __ceil__(self):
        return SchemeNumber(ceil(self.value))
    def __mod__(a, b):
        return SchemeNumber(a.value % b.value)
    def __add__(a, b):
        return SchemeNumber(a.value + b.value)
    def __neg__(self):
        return SchemeNumber(-self.value)
    def __sub__(a, b):
        return SchemeNumber(a.value - b.value)
    def __mul__(a, b):
        return SchemeNumber(a.value * b.value)
    def __truediv__(a, b):
        return SchemeNumber(a.value / b.value)
    def __pow__(a, b):
        return SchemeNumber(a.value ** b.value)
    def __int__(self):
        return floor(self.value)
    def __repr__(self):
        return str(self.value)

schemeNil = SchemeNil()
schemeZero = SchemeNumber(0)
schemeOne = SchemeNumber(1)
schemeTrue = SchemeBoolean(True)
schemeFalse = SchemeBoolean(False)
