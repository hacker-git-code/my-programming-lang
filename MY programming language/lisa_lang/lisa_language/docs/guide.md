# Lisa Programming Language Guide

Lisa is a modern, English-like programming language designed to be easy to learn and use.

## Installation and Setup

### VS Code Integration
1. Install the Lisa Language extension for VS Code
2. Open any `.lisa` file to automatically enable syntax highlighting
3. Use built-in snippets by typing:
   - `function` - Create a new function
   - `if` - Create an if statement
   - `ifelse` - Create an if-else statement
   - `loop` - Create a loop
   - `let` - Declare a variable
   - `import` - Import a module
   - `webpage` - Create a basic web page

### File Association
1. Run `register_lisa.ps1` as administrator to register `.lisa` files
2. Double-click any `.lisa` file to run it
3. Right-click a `.lisa` file and select "Edit with VS Code" to open it in VS Code

## Basic Syntax

### Variables
```lisa
let name be "John"
let age be 25
let height be 1.75
let is_student be true
```

### Math Operations
```lisa
let x be 10
let y be 5

let sum be add x y        # Addition
let diff be subtract x y  # Subtraction
let prod be multiply x y  # Multiplication
let quot be divide x y    # Division
```

### Strings
```lisa
let greeting be "Hello"
let name be "World"
let message be join greeting name  # Concatenation
print uppercase message   # Convert to uppercase
print lowercase message   # Convert to lowercase
```

### Lists
```lisa
let numbers be create list
append numbers 1
append numbers 2
append numbers 3

let fruits be ["apple", "banana", "orange"]
```

### Conditions
```lisa
if age is more than 18:
    print "Adult"
else:
    print "Minor"
end

if name equals "Lisa":
    print "Hello Lisa!"
end
```

### Loops
```lisa
repeat 5 times:
    print "Hello!"
end

loop through numbers:
    print current
end
```

### Functions
```lisa
function greet name:
    print "Hello, " + name + "!"
end

function add_numbers x y:
    return add x y
end

# Call functions
greet "Alice"
let result be add_numbers 5 3
```

### File Operations
```lisa
# Write to file
write file "test.txt" "Hello from Lisa!"

# Read from file
let content be read file "test.txt"
```

### Type Conversion
```lisa
let number_str be "123"
let actual_number be to number number_str

let age be 25
let age_str be to string age
```

## Best Practices

1. Use meaningful variable names
2. Add comments to explain your code
3. Keep functions small and focused
4. Use proper indentation
5. Break complex problems into smaller functions

## Examples

### Calculator Program
```lisa
function calculator operation x y:
    if operation equals "add":
        return add x y
    elif operation equals "subtract":
        return subtract x y
    elif operation equals "multiply":
        return multiply x y
    elif operation equals "divide":
        return divide x y
    else:
        return "Invalid operation"
    end
end

let result be calculator "add" 5 3
print "Result: " + to_string result
```

### Simple Game
```lisa
let secret be 42
let guessed be false

while not guessed:
    let guess be to number input "Guess the number: "
    if guess equals secret:
        print "You won!"
        let guessed be true
    elif guess is less than secret:
        print "Too low!"
    else:
        print "Too high!"
    end
end
