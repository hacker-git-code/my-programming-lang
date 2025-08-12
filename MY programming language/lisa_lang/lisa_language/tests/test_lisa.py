# Test suite for Lisa language features
import unittest
import sys
import os
from pathlib import Path

# Add parent directory to path to import lisa.py
sys.path.append(str(Path(__file__).parent.parent))
from lisa import LisaInterpreter

class TestLisaLanguage(unittest.TestCase):
    def setUp(self):
        self.interpreter = LisaInterpreter()
    
    def test_variables(self):
        code = """
        let x be 42
        let name be "Lisa"
        let pi be 3.14
        let is_true be true
        """
        result = self.interpreter.run(code)
        env = self.interpreter.get_environment()
        self.assertEqual(env.get("x"), 42)
        self.assertEqual(env.get("name"), "Lisa")
        self.assertAlmostEqual(env.get("pi"), 3.14)
        self.assertEqual(env.get("is_true"), True)
    
    def test_math_operations(self):
        code = """
        let a be 10
        let b be 5
        let sum be add a b
        let diff be subtract a b
        let prod be multiply a b
        let quot be divide a b
        """
        result = self.interpreter.run(code)
        env = self.interpreter.get_environment()
        self.assertEqual(env.get("sum"), 15)
        self.assertEqual(env.get("diff"), 5)
        self.assertEqual(env.get("prod"), 50)
        self.assertEqual(env.get("quot"), 2)
    
    def test_functions(self):
        code = """
        function add_nums x y:
            return add x y
        end
        let result be add_nums 3 4
        """
        result = self.interpreter.run(code)
        env = self.interpreter.get_environment()
        self.assertEqual(env.get("result"), 7)
    
    def test_lists(self):
        code = """
        let numbers be create list
        append numbers 1
        append numbers 2
        append numbers 3
        """
        result = self.interpreter.run(code)
        env = self.interpreter.get_environment()
        self.assertEqual(env.get("numbers"), [1, 2, 3])
    
    def test_conditions(self):
        code = """
        let x be 10
        if x more than 5 then
            let result be "greater"
        else
            let result be "lesser"
        end
        """
        result = self.interpreter.run(code)
        env = self.interpreter.get_environment()
        self.assertEqual(env.get("result"), "greater")

if __name__ == '__main__':
    unittest.main()
