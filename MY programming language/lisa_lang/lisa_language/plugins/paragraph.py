# plugins/paragraph.py

def register(register_command):
    def add_paragraph(args, context):
        context['html_lines'].append(f"<p>{' '.join(args)}</p>")
    
    register_command('add paragraph', add_paragraph)
