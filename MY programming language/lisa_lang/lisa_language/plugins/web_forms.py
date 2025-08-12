# plugins/web_forms.py
"""
Form elements for Lisa language
"""

def register(register_command):
    """Register all form-related commands"""
    
    def start_form(args, context):
        """Start a form section"""
        action = args[0] if args else ""
        context['html_lines'].append(f'<form action="{action}" method="post">')
        
    def end_form(args, context):
        """End a form section"""
        context['html_lines'].append('</form>')
        
    def add_input(args, context):
        """Add an input field"""
        if len(args) >= 2:
            input_type = args[0].strip('"')
            placeholder = ' '.join(args[1:]).strip('"')
            context['html_lines'].append(
                f'<input type="{input_type}" placeholder="{placeholder}">'
            )
            
    def add_button(args, context):
        """Add a button"""
        text = ' '.join(args).strip('"')
        context['html_lines'].append(f'<button>{text}</button>')
        
    # Register all commands
    register_command('start form', start_form)
    register_command('end form', end_form)
    register_command('add input', add_input)
    register_command('add button', add_button)