# plugins/functions.py
"""
Function and code reuse for Lisa language
"""

def register(register_command):
    """Register all function-related commands"""
    
    def define_function(args, context):
        """Define a new function"""
        if len(args) >= 2:
            func_name = args[0]
            params = args[1:]
            if 'functions' not in context:
                context['functions'] = {}
            context['functions'][func_name] = {
                'params': params,
                'body': []
            }
            context['in_function'] = func_name
            
    def end_function(args, context):
        """End function definition"""
        if 'in_function' in context:
            del context['in_function']
            
    def call_function(args, context):
        """Call a defined function"""
        if 'functions' in context and args[0] in context['functions']:
            func = context['functions'][args[0]]
            # Execute function body with parameters
            
    register_command('define', define_function)
    register_command('end function', end_function)
    register_command('call', call_function)