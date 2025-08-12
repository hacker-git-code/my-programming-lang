#!/usr/bin/env python3
"""
Lisa Programming Language
A modern, independent programming language
"""

import os
import re
import sys
import math
import importlib.util
import argparse
from datetime import datetime

class LisaValue:
    """Base class for all Lisa data types"""
    def __init__(self, value):
        self.value = value
        
    def __str__(self):
        return str(self.value)
        
    def __eq__(self, other):
        if isinstance(other, (int, float, str, bool)):
            return self.value == other
        return isinstance(other, LisaValue) and self.value == other.value
        
    def __repr__(self):
        return f"{self.__class__.__name__}({self.value!r})"

class LisaNumber(LisaValue):
    def __add__(self, other):
        return LisaNumber(self.value + other.value)
    def __sub__(self, other):
        return LisaNumber(self.value - other.value)
    def __mul__(self, other):
        return LisaNumber(self.value * other.value)
    def __truediv__(self, other):
        return LisaNumber(self.value / other.value)
    def __gt__(self, other):
        return LisaBoolean(self.value > other.value)
    def __lt__(self, other):
        return LisaBoolean(self.value < other.value)
    def __eq__(self, other):
        if isinstance(other, (int, float)):
            return self.value == other
        return isinstance(other, LisaNumber) and self.value == other.value

class LisaString(LisaValue):
    def __add__(self, other):
        return LisaString(self.value + str(other.value))
    def __eq__(self, other):
        if isinstance(other, str):
            return self.value == other
        return isinstance(other, LisaString) and self.value == other.value

class LisaBoolean(LisaValue):
    def __bool__(self):
        return bool(self.value)
    def __eq__(self, other):
        if isinstance(other, bool):
            return self.value == other
        return isinstance(other, LisaBoolean) and self.value == other.value
    def __and__(self, other):
        return LisaBoolean(self.value and other.value)
    def __or__(self, other):
        return LisaBoolean(self.value or other.value)
    def __not__(self):
        return LisaBoolean(not self.value)

class LisaList(LisaValue):
    def __init__(self, items=None):
        super().__init__(items if items is not None else [])
        
    def append(self, item):
        self.value.append(item)
        return self
        
    def __getitem__(self, index):
        return self.value[index]
        
    def __len__(self):
        return len(self.value)
    
    def __eq__(self, other):
        return isinstance(other, LisaList) and self.value == other.value

class LisaFunction:
    def __init__(self, params, body, env):
        self.params = params
        self.body = body
        self.env = env
        
    def call(self, args):
        if len(args) != len(self.params):
            raise TypeError(f"Expected {len(self.params)} arguments, got {len(args)}")
        new_env = Environment(self.env)
        for param, arg in zip(self.params, args):
            new_env.define(param, arg)
        interpreter = Interpreter()
        return interpreter.interpret(self.body, new_env)

class LisaBuiltin:
    def __init__(self, params, func):
        self.params = params
        self.func = func
        
    def call(self, args):
        if len(args) != len(self.params):
            raise TypeError(f"Expected {len(self.params)} arguments, got {len(args)}")
        return self.func(*args)

class Environment:
    """Environment for variable and function storage"""
    def __init__(self, parent=None):
        self.values = {}
        self.parent = parent
        
    def define(self, name, value):
        self.values[name] = value
        
    def get(self, name):
        if name in self.values:
            return self.values[name]
        if self.parent:
            return self.parent.get(name)
        raise NameError(f"Name '{name}' is not defined")
        
    def set(self, name, value):
        if name in self.values:
            self.values[name] = value
            return
        if self.parent:
            self.parent.set(name, value)
            return
        raise NameError(f"Name '{name}' is not defined")

class LisaInterpreter:
    def __init__(self):
        self.version = "1.0.0"
        self.global_env = Environment()
        
        # Built-in constants
        self.global_env.define('true', LisaBoolean(True))
        self.global_env.define('false', LisaBoolean(False))
        self.global_env.define('nothing', LisaValue(None))
        
        # Load standard library
        self.setup_stdlib()
      def setup_stdlib(self):
        """Set up Lisa's standard library"""
        # Math operations
        def check_number(x):
            if isinstance(x, (int, float)):
                return x
            return x.value if isinstance(x, LisaValue) else float(x)

        self.global_env.define('add', LisaBuiltin(['x', 'y'],
            lambda x, y: LisaNumber(check_number(x) + check_number(y))))
        self.global_env.define('subtract', LisaBuiltin(['x', 'y'],
            lambda x, y: LisaNumber(check_number(x) - check_number(y))))
        self.global_env.define('multiply', LisaBuiltin(['x', 'y'],
            lambda x, y: LisaNumber(check_number(x) * check_number(y))))
        self.global_env.define('divide', LisaBuiltin(['x', 'y'],
            lambda x, y: LisaNumber(check_number(x) / check_number(y))))            # Comparison operations
        self.global_env.define('equals', LisaBuiltin(['x', 'y'],
            lambda x, y: LisaBoolean(x == y if isinstance(x, (int, float, str, bool)) else x.value == y.value)))
        self.global_env.define('more than', LisaBuiltin(['x', 'y'],
            lambda x, y: LisaBoolean(check_number(x) > check_number(y))))
        self.global_env.define('less than', LisaBuiltin(['x', 'y'],
            lambda x, y: LisaBoolean(check_number(x) < check_number(y))))
            
        # List operations
        def create_list():
            return LisaList([])
        self.global_env.define('create list', LisaBuiltin([], create_list))
        
        def append_item(lst, item):
            if not isinstance(lst, LisaList):
                raise TypeError("First argument must be a list")
            lst.append(item if isinstance(item, LisaValue) else LisaValue(item))
            return lst
        self.global_env.define('append', LisaBuiltin(['list', 'item'], append_item))
        
        def get_length(obj):
            if isinstance(obj, (LisaString, LisaList)):
                return LisaNumber(len(obj.value))
            raise TypeError("Object has no length")
        self.global_env.define('length', LisaBuiltin(['obj'], get_length))
            
        # String operations
        self.global_env.define('join', LisaBuiltin(['str1', 'str2'],
            lambda s1, s2: LisaString(str(s1.value) + str(s2.value))))
        self.global_env.define('uppercase', LisaBuiltin(['text'],
            lambda t: LisaString(str(t.value).upper())))
        self.global_env.define('lowercase', LisaBuiltin(['text'],
            lambda t: LisaString(str(t.value).lower())))
        
        # I/O functions
        self.global_env.define('print', LisaBuiltin(['text'],
            lambda t: print(t.value) or LisaValue(None)))
        self.global_env.define('input', LisaBuiltin(['prompt'],
            lambda p: LisaString(input(str(p.value)))))
        self.global_env.define('read file', LisaBuiltin(['filename'],
            lambda f: LisaString(open(str(f.value), 'r').read())))
        self.global_env.define('write file', LisaBuiltin(['filename', 'content'],
            lambda f, c: LisaValue(open(str(f.value), 'w').write(str(c.value)))))
            
        # Type conversion
        self.global_env.define('to number', LisaBuiltin(['value'],
            lambda v: LisaNumber(float(str(v.value)))))
        self.global_env.define('to string', LisaBuiltin(['value'],
            lambda v: LisaString(str(v.value))))
        self.global_env.define('to boolean', LisaBuiltin(['value'],
            lambda v: LisaBoolean(bool(v.value))))

    def evaluate(self, expr, env=None):
        """Evaluate a Lisa expression"""
        if env is None:
            env = self.global_env
            
        if isinstance(expr, str):
            # Variable lookup
            return env.get(expr)
        elif isinstance(expr, (int, float)):
            # Numbers
            return LisaNumber(expr)
        elif isinstance(expr, list):
            # Function calls
            if not expr:
                return None
            if expr[0] == 'let':
                # Variable definition
                _, name, _, value = expr
                evaluated_value = self.evaluate(value, env)
                env.define(name, evaluated_value)
                return evaluated_value
            elif expr[0] == 'function':
                # Function definition
                _, name, params, *body = expr
                function = LisaFunction(params, body, env)
                env.define(name, function)
                return function
            elif expr[0] == 'if':
                # If statement
                _, condition, then_expr, *else_expr = expr
                if self.evaluate(condition, env).value:
                    return self.evaluate(then_expr, env)
                elif else_expr:
                    return self.evaluate(else_expr[0], env)
            else:
                # Function call
                func = self.evaluate(expr[0], env)
                args = [self.evaluate(arg, env) for arg in expr[1:]]
                return func(*args)
                
    def run_file(self, filename):
        """Run a Lisa program from file"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                code = f.read()
            return self.run_code(code)
        except Exception as e:
            print(f"Error running {filename}: {str(e)}")
            
    def run_code(self, code):
        """Run Lisa code and return the result"""
        parser = LisaParser()
        ast = parser.parse(code)
        interpreter = Interpreter()
        return interpreter.interpret(ast, self.global_env)
    
    def run(self, code):
        """Run Lisa code from a string"""
        try:
            return self.run_code(code)
        except Exception as e:
            raise RuntimeError(f"Error running code: {e}")
    
    def get_environment(self):
        """Get the current environment for testing"""
        return self.global_env

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value

class LisaParser:
    def parse(self, code):
        """Parse Lisa code into an AST"""
        self.current_line = 1
        self.tokens = self.tokenize(code)
        self.current = 0
        
        ast = []
        while not self.is_at_end():
            stmt = self.parse_statement()
            if stmt:
                ast.append(stmt)
        return ast
      def tokenize(self, code):
        """Convert code into tokens"""
        tokens = []
        current = ''
        line = 1
        i = 0
        
        # List of multi-word commands
        commands = ['create list', 'more than', 'less than']
        
        while i < len(code):
            char = code[i]
            
            # Handle whitespace
            if char.isspace():
                if current:
                    # Check if this could be part of a multi-word command
                    found_command = False
                    for cmd in commands:
                        if code[i:].lstrip().startswith(cmd[len(current)+1:]) and current == cmd.split()[0]:
                            # This is part of a multi-word command
                            current += ' ' + cmd.split()[1]
                            i += len(cmd.split()[1]) + 1
                            found_command = True
                            break
                    
                    if not found_command:
                        tokens.append(Token('WORD', current))
                        current = ''
                
                if char == '\n':
                    line += 1
                i += 1
                continue
                
            # Handle strings
            if char == '"':
                if current:
                    tokens.append(Token('WORD', current))
                    current = ''
                i += 1
                string_value = ''
                while i < len(code) and code[i] != '"':
                    if code[i] == '\n':
                        line += 1
                    string_value += code[i]
                    i += 1
                if i < len(code):  # Skip closing quote
                    i += 1
                tokens.append(Token('STRING', string_value))
                continue
                
            # Handle numbers
            if char.isdigit() or (char == '.' and i + 1 < len(code) and code[i + 1].isdigit()):
                num = ''
                while i < len(code) and (code[i].isdigit() or code[i] == '.'):
                    num += code[i]
                    i += 1
                try:
                    value = float(num) if '.' in num else int(num)
                    tokens.append(Token('NUMBER', value))
                except ValueError:
                    raise SyntaxError(f"Invalid number format: {num}")
                continue
                
            # Handle special characters
            if char in ':()[]{}':
                if current:
                    tokens.append(Token('WORD', current))
                    current = ''
                tokens.append(Token('SYMBOL', char))
                i += 1
                continue
                
            # Build up word tokens
            current += char
            i += 1
            
        if current:
            tokens.append(Token('WORD', current))
            
        return tokens

    def parse_statement(self):
        """Parse a single statement"""
        if self.match('WORD', 'let'):
            return self.parse_let()
        elif self.match('WORD', 'function'):
            return self.parse_function()
        elif self.match('WORD', 'if'):
            return self.parse_if()
        elif self.match('WORD', 'loop'):
            return self.parse_loop()
        elif self.match('WORD', 'return'):
            return ['return', self.parse_expression()]
        else:
            return self.parse_expression()
            
    def parse_let(self):
        """Parse a let statement"""
        name = self.consume('WORD', "Expected variable name").value
        self.consume('WORD', "Expected 'be'", value='be')
        value = self.parse_expression()
        return ['let', name, 'be', value]
        
    def parse_function(self):
        """Parse a function definition"""
        name = self.consume('WORD', "Expected function name").value
        params = []
        while not self.check('SYMBOL', ':'):
            params.append(self.consume('WORD', "Expected parameter name").value)
        self.consume('SYMBOL', "Expected ':' after parameters", value=':')
        body = []
        while not self.match('WORD', 'end'):
            if self.is_at_end():
                raise SyntaxError("Unterminated function body, expected 'end'")
            stmt = self.parse_statement()
            if stmt:
                body.append(stmt)
        return ['function', name, params, *body]
        
    def parse_if(self):
        """Parse an if statement"""
        condition = self.parse_expression()
        self.consume('WORD', "Expected 'then'", value='then')
        then_branch = []
        else_branch = []
        
        while not (self.check('WORD', 'end') or self.check('WORD', 'else')):
            if self.is_at_end():
                raise SyntaxError("Unterminated if statement")
            stmt = self.parse_statement()
            if stmt:
                then_branch.append(stmt)
                
        if self.match('WORD', 'else'):
            while not self.match('WORD', 'end'):
                if self.is_at_end():
                    raise SyntaxError("Unterminated else block")
                stmt = self.parse_statement()
                if stmt:
                    else_branch.append(stmt)
        else:
            self.consume('WORD', "Expected 'end'", value='end')
            
        return ['if', condition, then_branch, else_branch]
        
    def parse_loop(self):
        """Parse a loop statement"""
        if self.match('WORD', 'through'):
            collection = self.parse_expression()
            self.consume('SYMBOL', "Expected ':' after loop expression", value=':')
            body = []
            while not self.match('WORD', 'end'):
                if self.is_at_end():
                    raise SyntaxError("Unterminated loop")
                stmt = self.parse_statement()
                if stmt:
                    body.append(stmt)
            return ['loop', 'through', collection, body]
        else:
            count = self.parse_expression()
            self.consume('WORD', "Expected 'times'", value='times')
            self.consume('SYMBOL', "Expected ':' after loop count", value=':')
            body = []
            while not self.match('WORD', 'end'):
                if self.is_at_end():
                    raise SyntaxError("Unterminated loop")
                stmt = self.parse_statement()
                if stmt:
                    body.append(stmt)
            return ['loop', 'times', count, body]
    
    def parse_expression(self):
        """Parse an expression"""
        if self.check('STRING'):
            return self.consume('STRING').value
        elif self.check('NUMBER'):
            return self.consume('NUMBER').value
        elif self.check('WORD'):
            if self.peek_next() and self.peek_next().type == 'WORD':
                # Function call or operator
                func = self.consume('WORD').value
                args = []
                while not (self.is_at_end() or self.check('SYMBOL', ':') or self.check('WORD', 'end')):
                    args.append(self.parse_expression())
                return [func, *args]
            else:
                # Variable reference
                return self.consume('WORD').value
        else:
            raise SyntaxError(f"Unexpected token: {self.peek()}")
            
    def match(self, type, value=None):
        """Check if current token matches and advance"""
        if self.check(type, value):
            self.current += 1
            return True
        return False
        
    def check(self, type, value=None):
        """Check if current token matches without advancing"""
        if self.is_at_end():
            return False
        return (self.peek().type == type and 
                (value is None or self.peek().value == value))
                
    def consume(self, type, message="", value=None):
        """Consume current token if it matches or raise error"""
        if self.check(type, value):
            return self.advance()
        raise SyntaxError(f"{message} at line {self.current_line}")
        
    def peek(self):
        """Look at current token"""
        if self.is_at_end():
            return None
        return self.tokens[self.current]
        
    def peek_next(self):
        """Look at next token"""
        if self.current + 1 >= len(self.tokens):
            return None
        return self.tokens[self.current + 1]
        
    def is_at_end(self):
        """Check if we've run out of tokens"""
        return self.current >= len(self.tokens)
        
    def advance(self):
        """Move to next token"""
        if not self.is_at_end():
            token = self.tokens[self.current]
            self.current += 1
            return token

class Interpreter:
    """Interpret the AST and execute Lisa code"""
    def __init__(self):
        self.current_env = None
        
    def interpret(self, ast, env):
        """Execute a list of statements"""
        self.current_env = env
        result = None
        for stmt in ast:
            result = self.execute(stmt)
        return result
          def execute(self, stmt):
        """Execute a single statement"""
        if isinstance(stmt, (int, float, str)):
            if isinstance(stmt, bool) or (isinstance(stmt, str) and stmt.lower() in ('true', 'false')):
                return LisaBoolean(bool(stmt) if isinstance(stmt, bool) else stmt.lower() == 'true')
            return self.evaluate_literal(stmt)
            
        if not isinstance(stmt, list):
            # Handle multi-word identifiers
            if isinstance(stmt, str) and ' ' in stmt:
                parts = stmt.split()
                return self.execute([parts[0], parts[1]])
            return self.current_env.get(stmt)
            
        if not stmt:
            return None
            
        # Handle different statement types
        command = stmt[0]
        
        if command == 'let':
            # Variable definition
            _, name, _, value = stmt
            evaluated = self.execute(value)
            self.current_env.define(name, evaluated)
            return evaluated
            
        elif command == 'function':
            # Function definition
            _, name, params, *body = stmt
            func = LisaFunction(params, body, self.current_env)
            self.current_env.define(name, func)
            return func
            
        elif command == 'if':
            # If statement
            _, condition, then_branch, else_branch = stmt
            if self.execute(condition).value:
                return self.interpret(then_branch, self.current_env)
            elif else_branch:
                return self.interpret(else_branch, self.current_env)
                
        elif command == 'loop':
            # Loop statement
            if stmt[1] == 'through':
                # Iteration loop
                _, _, collection, body = stmt
                result = None
                items = self.execute(collection)
                for item in items.value:
                    loop_env = Environment(self.current_env)
                    loop_env.define('current', item if isinstance(item, LisaValue) else LisaValue(item))
                    saved_env = self.current_env
                    self.current_env = loop_env
                    result = self.interpret(body, loop_env)
                    self.current_env = saved_env
                return result
            else:
                # Count loop
                _, _, count, body = stmt
                result = None
                times = int(self.execute(count).value)
                for _ in range(times):
                    result = self.interpret(body, self.current_env)
                return result
                
        elif command == 'return':
            # Return statement
            _, value = stmt
            return self.execute(value)
              else:
            # Function call
            try:
                # Handle multi-word function names
                if isinstance(command, str) and ' ' in command:
                    parts = command.split()
                    func = self.current_env.get(' '.join(parts))
                else:
                    func = self.execute(command)
                
                if not isinstance(func, (LisaFunction, LisaBuiltin)):
                    if isinstance(func, LisaValue):
                        # Try to get the actual function
                        func = self.current_env.get(func.value)
                    if not isinstance(func, (LisaFunction, LisaBuiltin)):
                        raise TypeError(f"{command} is not callable")
                
                args = [self.execute(arg) for arg in stmt[1:]]
                return func.call(args)
            except Exception as e:
                raise RuntimeError(f"Error calling {command}: {str(e)}")
            
    def evaluate_literal(self, value):
        """Convert Python literals to Lisa values"""
        if isinstance(value, bool):
            return LisaBoolean(value)
        elif isinstance(value, (int, float)):
            return LisaNumber(value)
        elif isinstance(value, str):
            return LisaString(value)
        elif isinstance(value, list):
            return LisaList([self.evaluate_literal(item) for item in value])
        return value  # Already a Lisa value

def main():
    parser = argparse.ArgumentParser(description='Lisa Programming Language')
    parser.add_argument('file', nargs='?', help='Lisa file to run')
    parser.add_argument('-c', '--command', help='Program passed in as string')
    parser.add_argument('-i', '--interactive', action='store_true', help='Interactive mode')
    parser.add_argument('-v', '--version', action='store_true', help='Show version')
    
    args = parser.parse_args()
    
    interpreter = LisaInterpreter()
    
    if args.version:
        print(f"Lisa {interpreter.version}")
        return
        
    if args.command:
        interpreter.run_code(args.command)
    elif args.interactive:
        print(f"Lisa {interpreter.version} on {sys.platform}")
        print('Type "help", "copyright", or "license" for more information.')
        while True:
            try:
                code = input('Lisa> ')
                if code.lower() in ['exit', 'quit']:
                    break
                if code.strip():
                    interpreter.run_code(code)
            except KeyboardInterrupt:
                print("\nKeyboardInterrupt")
            except EOFError:
                break
            except Exception as e:
                print(f"Error: {e}")
        print("\nGoodbye!")
    elif args.file:
        interpreter.run_file(args.file)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()