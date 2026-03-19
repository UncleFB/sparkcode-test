#!/usr/bin/env python3
"""
Technical Research Document Generator
Generate structured technical research documents based on YAML templates.
"""

import argparse
import yaml
import os
import re
from typing import Dict, Any, List

class TechResearchGenerator:
    """Generate technical research documents from templates."""
    
    def __init__(self, template_path: str):
        """Initialize with a template file.
        
        Args:
            template_path: Path to the YAML template file
        """
        self.template_path = template_path
        self.template = self._load_template()
        self.data = {}
    
    def _load_template(self) -> Dict[str, Any]:
        """Load and parse the YAML template.
        
        Returns:
            Parsed template as a dictionary
        """
        if not os.path.exists(self.template_path):
            raise FileNotFoundError(f"Template file not found: {self.template_path}")
        
        with open(self.template_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def _interpolate(self, text: str) -> str:
        """Replace variables in text with actual values.
        
        Args:
            text: Text containing variables in {{var_name}} format
            
        Returns:
            Text with variables replaced
        """
        def replace_var(match):
            var_name = match.group(1)
            return self.data.get(var_name, f"{{{{{var_name}}}}}")
        
        return re.sub(r'{{(\w+)}}', replace_var, text)
    
    def collect_input(self, interactive: bool = True, cli_args: Dict[str, Any] = None):
        """Collect input data from user.
        
        Args:
            interactive: Whether to use interactive mode
            cli_args: Command line arguments to use instead of interactive input
        """
        # Start with CLI args if provided
        if cli_args:
            self.data.update(cli_args)
        
        # Collect required fields from template
        for section in self.template.get('sections', []):
            # Process section-level variables
            section_title = self._interpolate(section['title'])
            
            # Collect subsection data
            if 'subsections' in section:
                for subsection in section['subsections']:
                    if subsection.get('required', False) or interactive:
                        var_name = subsection['name']
                        if var_name not in self.data or interactive:
                            if interactive:
                                print(f"\n{section_title}")
                                print(f"{subsection['title']}")
                                print(f"Placeholder: {subsection['placeholder']}")
                                value = input(f"Enter {var_name}: ")
                                self.data[var_name] = value
            
            # Process table sections
            elif section.get('type') == 'table':
                headers = [self._interpolate(h) for h in section['headers']]
                if interactive:
                    print(f"\n{section_title}")
                    print("Table format:")
                    print("|", "|".join(headers), "|")
                    print("|", "|".join(["---" for _ in headers]), "|")
                    for row in section['rows']:
                        print("|", "|".join(row), "|")
                    # Allow user to update table if needed
                    update_table = input("Would you like to update this table? (y/n): ")
                    if update_table.lower() == 'y':
                        # In a real implementation, we would provide a more robust table editor
                        print("Table editing is not fully implemented in this version.")
            
            # Process other section types
            else:
                var_name = section['name']
                if var_name not in self.data or interactive:
                    if interactive:
                        print(f"\n{section_title}")
                        placeholder = section.get('placeholder', '')
                        if placeholder:
                            print(f"Placeholder: {placeholder}")
                        value = input(f"Enter {var_name}: ")
                        self.data[var_name] = value
    
    def generate_document(self) -> str:
        """Generate the Markdown document based on template and data.
        
        Returns:
            Generated Markdown document as a string
        """
        content = []
        
        for section in self.template.get('sections', []):
            # Add section title
            section_title = self._interpolate(section['title'])
            content.append(section_title)
            content.append("")
            
            # Process subsections
            if 'subsections' in section:
                for subsection in section['subsections']:
                    # Add subsection title
                    subsection_title = self._interpolate(subsection['title'])
                    content.append(subsection_title)
                    content.append("")
                    
                    # Add subsection content
                    var_name = subsection['name']
                    value = self.data.get(var_name, subsection.get('placeholder', ''))
                    content.append(value)
                    content.append("")
            
            # Process table sections
            elif section.get('type') == 'table':
                headers = [self._interpolate(h) for h in section['headers']]
                content.append(f"| {' | '.join(headers)} |")
                content.append(f"| {' | '.join(['---' for _ in headers])} |")
                
                # Add table rows
                for row in section['rows']:
                    content.append(f"| {' | '.join(row)} |")
                content.append("")
            
            # Process other section types
            else:
                var_name = section['name']
                value = self.data.get(var_name, section.get('placeholder', ''))
                content.append(value)
                content.append("")
        
        return '\n'.join(content)
    
    def save_document(self, output_path: str):
        """Save the generated document to a file.
        
        Args:
            output_path: Path to save the document
        """
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(self.generate_document())
        print(f"Document saved to: {output_path}")

def main():
    """Main function to handle command line execution."""
    parser = argparse.ArgumentParser(description='Generate technical research documents')
    
    # Basic options
    parser.add_argument('--template', '-t', default='template.yaml', 
                        help='Path to YAML template file')
    parser.add_argument('--output', '-o', default='tech-research-report.md', 
                        help='Output Markdown file name (will be saved in docs/ folder)')
    parser.add_argument('--interactive', '-i', action='store_true', 
                        help='Run in interactive mode')
    
    # Common document fields
    parser.add_argument('--tech-name', help='Technology name')
    parser.add_argument('--background', help='Research background')
    parser.add_argument('--objectives', help='Research objectives')
    parser.add_argument('--scope', help='Research scope')
    parser.add_argument('--tech-1', help='First technology to compare')
    parser.add_argument('--tech-2', help='Second technology to compare')
    parser.add_argument('--tech-3', help='Third technology to compare')
    
    args = parser.parse_args()
    
    # Get absolute paths
    template_path = os.path.abspath(args.template)
    
    # Create docs folder if it doesn't exist
    docs_folder = os.path.join(os.getcwd(), 'docs')
    if not os.path.exists(docs_folder):
        os.makedirs(docs_folder)
        print(f"Created docs folder: {docs_folder}")
    
    # Set output path to docs folder
    output_filename = args.output
    if not output_filename.endswith('.md'):
        output_filename += '.md'
    output_path = os.path.join(docs_folder, output_filename)
    
    # Create generator instance
    generator = TechResearchGenerator(template_path)
    
    # Collect input
    cli_args = {
        'tech_name': args.tech_name,
        'background': args.background,
        'objectives': args.objectives,
        'scope': args.scope,
        'tech_1': args.tech_1,
        'tech_2': args.tech_2,
        'tech_3': args.tech_3,
    }
    # Remove None values
    cli_args = {k: v for k, v in cli_args.items() if v is not None}
    
    generator.collect_input(interactive=args.interactive, cli_args=cli_args)
    
    # Generate and save document
    generator.save_document(output_path)
    print("\nDocument generation completed!")
    print(f"Generated file: {output_path}")

if __name__ == '__main__':
    main()
