# plugins/web_basics.py
"""
Basic web elements for Lisa language
"""

def register(register_command):
    """Register all web-related commands"""
    
    def add_heading(args, context):
        """Add HTML heading"""
        if not args:
            print("Error: Heading text required")
            return
            
        text = ' '.join(args)
        # Handle quoted text
        if text.startswith('"') and text.endswith('"'):
            text = text[1:-1]
            
        context['html_lines'].append(f"<h1>{text}</h1>")
        
    def add_paragraph(args, context):
        """Add HTML paragraph"""
        if not args:
            print("Error: Paragraph text required")
            return
            
        text = ' '.join(args)
        # Handle quoted text
        if text.startswith('"') and text.endswith('"'):
            text = text[1:-1]
            
        context['html_lines'].append(f"<p>{text}</p>")
        
    def add_button(args, context):
        """Add HTML button"""
        if not args:
            print("Error: Button text required")
            return
            
        text = ' '.join(args)
        # Handle quoted text
        if text.startswith('"') and text.endswith('"'):
            text = text[1:-1]
            
        context['html_lines'].append(f'<button>{text}</button>')
        
    def add_image(args, context):
        """Add an image to the website"""
        if len(args) >= 2:
            src = args[0].strip('"')
            alt = ' '.join(args[1:]).strip('"')
            context['html_lines'].append(f'<img src="{src}" alt="{alt}">')
        else:
            print("Error: add image requires URL and alt text")
            
    def add_link(args, context):
        """Add a link to the website"""
        if len(args) >= 2:
            text = args[0].strip('"')
            url = args[1].strip('"')
            context['html_lines'].append(f'<a href="{url}">{text}</a>')
        else:
            print("Error: add link requires text and URL")
        
    def add_list(args, context):
        """Add HTML unordered list"""
        if not args:
            print("Error: List items required")
            return
            
        items_text = ' '.join(args)
        # Handle quoted list
        if items_text.startswith('"') and items_text.endswith('"'):
            items_text = items_text[1:-1]
            
        items = [item.strip() for item in items_text.split(',')]
        
        context['html_lines'].append('<ul>')
        for item in items:
            context['html_lines'].append(f'<li>{item}</li>')
        context['html_lines'].append('</ul>')
        
    def add_style(args, context):
        """Add CSS styling to the website"""
        style = ' '.join(args)
        if 'css_styles' not in context:
            context['css_styles'] = []
        context['css_styles'].append(style)
        
    def set_title(args, context):
        """Set the title of the website"""
        if not args:
            print("Error: Title required")
            return
            
        title = ' '.join(args)
        # Handle quoted title
        if title.startswith('"') and title.endswith('"'):
            title = title[1:-1]
            
        # Find the <title> tag and replace it
        for i, line in enumerate(context['html_lines']):
            if '<title>' in line:
                context['html_lines'][i] = f'<title>{title}</title>'
                return
                
        # If <title> not found, add it before </head>
        for i, line in enumerate(context['html_lines']):
            if '</head>' in line:
                context['html_lines'].insert(i, f'<title>{title}</title>')
                return
        
    # Register all commands
    register_command('add heading', add_heading)
    register_command('add paragraph', add_paragraph)
    register_command('add button', add_button)
    register_command('add image', add_image)
    register_command('add link', add_link)
    register_command('add list', add_list)
    register_command('add style', add_style)
    register_command('set title', set_title)