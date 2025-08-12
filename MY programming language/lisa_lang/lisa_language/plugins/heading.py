# plugins/heading.py

def register(register_command):
    def add_heading(args, context):
        context['html_lines'].append(f"<h1>{' '.join(args)}</h1>")
    
    register_command('add heading', add_heading)
