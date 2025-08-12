# plugins/control_flow.py
"""
Control flow elements for Lisa language (if, loops, etc.)
"""

def register(register_command):
    """Register all control flow commands"""
    
    def if_condition(args, context):
        """Handle if conditions"""
        condition = ' '.join(args)
        context['in_condition'] = True
        context['condition_result'] = eval(condition, {}, context['variables'])
        
    def else_block(args, context):
        """Handle else blocks"""
        if 'in_condition' in context:
            context['condition_result'] = not context['condition_result']
            
    def end_if(args, context):
        """End an if block"""
        if 'in_condition' in context:
            del context['in_condition']
            del context['condition_result']
            
    def repeat_times(args, context):
        """Handle repeat loops"""
        if len(args) >= 2 and args[1] == 'times':
            try:
                count = int(args[0])
                context['repeat_count'] = count
            except ValueError:
                print("Error: repeat requires a number")
                
    register_command('if', if_condition)
    register_command('else', else_block)
    register_command('end if', end_if)
    register_command('repeat', repeat_times)