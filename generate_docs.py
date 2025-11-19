#!/usr/bin/env python3
"""
World's Best Repo Book Generator and Index Builder
Comprehensive documentation generator for SuperAGI repository
"""

import os
import json
import re
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import traceback

class RepoDocGenerator:
    def __init__(self, repo_root='.', docs_dir='./docs'):
        self.repo_root = Path(repo_root)
        self.docs_dir = Path(docs_dir)
        self.progress_log = self.docs_dir / '.progress.log'
        self.manifest_path = self.docs_dir / 'manifest.json'
        self.verification_issues = []
        self.processed_files = set()
        self.all_keywords = defaultdict(list)  # keyword -> list of (file, description)
        self.folder_structure = defaultdict(list)  # folder -> list of files

        # Load manifest
        with open(self.manifest_path, 'r') as f:
            self.manifest = json.load(f)

        # Load progress if exists
        if self.progress_log.exists():
            with open(self.progress_log, 'r') as f:
                for line in f:
                    if line.strip():
                        self.processed_files.add(line.strip())

    def log_progress(self, file_path):
        """Log processed file"""
        with open(self.progress_log, 'a') as f:
            f.write(f"{file_path}\n")
        self.processed_files.add(file_path)

    def should_process(self, file_path):
        """Check if file should be processed"""
        return file_path not in self.processed_files

    def extract_keywords(self, content, file_path):
        """Extract keywords from source code"""
        keywords = {}

        # Python keywords: classes, functions, variables
        if file_path.endswith('.py'):
            # Classes
            for match in re.finditer(r'class\s+(\w+)', content):
                name = match.group(1)
                keywords[name] = {
                    'type': 'class',
                    'line': content[:match.start()].count('\n') + 1,
                    'description': f'Class {name} defined in {file_path}'
                }

            # Functions/methods
            for match in re.finditer(r'def\s+(\w+)', content):
                name = match.group(1)
                keywords[name] = {
                    'type': 'function',
                    'line': content[:match.start()].count('\n') + 1,
                    'description': f'Function {name} defined in {file_path}'
                }

            # Imports
            for match in re.finditer(r'(?:from|import)\s+([\w.]+)', content):
                name = match.group(1)
                if name not in keywords:
                    keywords[name] = {
                        'type': 'import',
                        'line': content[:match.start()].count('\n') + 1,
                        'description': f'Imported module {name}'
                    }

        # JavaScript/TypeScript
        elif file_path.endswith(('.js', '.jsx', '.ts', '.tsx')):
            # Classes
            for match in re.finditer(r'class\s+(\w+)', content):
                name = match.group(1)
                keywords[name] = {
                    'type': 'class',
                    'line': content[:match.start()].count('\n') + 1,
                    'description': f'Class {name} defined in {file_path}'
                }

            # Functions
            for match in re.finditer(r'(?:function\s+(\w+)|const\s+(\w+)\s*=\s*(?:\([^)]*\)|async)?\s*=>)', content):
                name = match.group(1) or match.group(2)
                if name:
                    keywords[name] = {
                        'type': 'function',
                        'line': content[:match.start()].count('\n') + 1,
                        'description': f'Function {name} defined in {file_path}'
                    }

        # YAML/JSON configuration keys
        elif file_path.endswith(('.yaml', '.yml', '.json')):
            for match in re.finditer(r'["\']?(\w+)["\']?\s*:', content):
                name = match.group(1)
                if len(name) > 2:  # Skip very short keys
                    keywords[name] = {
                        'type': 'config_key',
                        'line': content[:match.start()].count('\n') + 1,
                        'description': f'Configuration key {name}'
                    }

        # Generic: Extract CamelCase and snake_case identifiers
        for match in re.finditer(r'\b([A-Z][a-zA-Z0-9_]*|[a-z][a-z0-9_]*[A-Z][a-zA-Z0-9_]*)\b', content):
            name = match.group(1)
            if len(name) > 3 and name not in keywords:
                keywords[name] = {
                    'type': 'identifier',
                    'line': content[:match.start()].count('\n') + 1,
                    'description': f'Identifier {name} in {file_path}'
                }

        return keywords

    def analyze_code_structure(self, content, file_path):
        """Analyze code structure for detailed walkthrough"""
        structure = {
            'imports': [],
            'classes': [],
            'functions': [],
            'global_vars': [],
            'constants': []
        }

        if file_path.endswith('.py'):
            # Imports
            for match in re.finditer(r'(from\s+[\w.]+\s+import\s+.+|import\s+[\w.,\s]+)', content):
                structure['imports'].append(match.group(1).strip())

            # Classes with docstrings
            for match in re.finditer(r'class\s+(\w+).*?:\s*(?:"""(.*?)"""|\'\'\'(.*?)\'\'\')?', content, re.DOTALL):
                class_name = match.group(1)
                docstring = match.group(2) or match.group(3) or "No docstring"
                structure['classes'].append({
                    'name': class_name,
                    'docstring': docstring.strip()[:200] if docstring else "No docstring",
                    'line': content[:match.start()].count('\n') + 1
                })

            # Functions with signatures
            for match in re.finditer(r'def\s+(\w+)\s*\((.*?)\).*?:\s*(?:"""(.*?)"""|\'\'\'(.*?)\'\'\')?', content, re.DOTALL):
                func_name = match.group(1)
                params = match.group(2).strip()
                docstring = match.group(3) or match.group(4) or "No docstring"
                structure['functions'].append({
                    'name': func_name,
                    'params': params,
                    'docstring': docstring.strip()[:200] if docstring else "No docstring",
                    'line': content[:match.start()].count('\n') + 1
                })

            # Global variables and constants
            for match in re.finditer(r'^([A-Z_][A-Z0-9_]*)\s*=\s*(.+)$', content, re.MULTILINE):
                structure['constants'].append({
                    'name': match.group(1),
                    'value': match.group(2).strip()[:100],
                    'line': content[:match.start()].count('\n') + 1
                })

        return structure

    def find_related_files(self, file_path, content):
        """Find related files based on imports and references"""
        related = set()

        if file_path.endswith('.py'):
            # Find imports
            for match in re.finditer(r'from\s+([\w.]+)\s+import|import\s+([\w.]+)', content):
                module = match.group(1) or match.group(2)
                # Convert module path to file path
                potential_path = module.replace('.', '/') + '.py'
                if (self.repo_root / potential_path).exists():
                    related.add(potential_path)

        return list(related)

    def generate_file_docs(self, file_info):
        """Generate comprehensive documentation for a single file"""
        file_path = file_info['path']
        rel_path = file_path.lstrip('./')

        # Create output directory structure
        doc_path = self.docs_dir / rel_path
        doc_path.parent.mkdir(parents=True, exist_ok=True)

        docs_file = doc_path.parent / f"{doc_path.name}_docs.md"

        try:
            # For binary files, create minimal documentation
            if file_info['is_binary']:
                content = f"""# {rel_path} - Binary File Documentation

## File Metadata
- **Path**: `{rel_path}`
- **Type**: Binary file
- **Size**: {file_info['size']:,} bytes ({file_info['size']/(1024*1024):.2f} MB)
- **Extension**: `{file_info['extension']}`

## Description
This is a binary file that cannot be directly documented.

**Handling**: This file should be handled as binary data. Common uses for `{file_info['extension']}` files:
- Images: `.png`, `.jpg`, `.gif`
- Archives: `.zip`, `.tar`, `.gz`
- Compiled: `.pyc`, `.so`, `.dll`
- Fonts: `.woff`, `.ttf`, `.eot`

## Related Files
See the folder index for related configuration or usage files.
"""
                with open(docs_file, 'w', encoding='utf-8') as f:
                    f.write(content)

                return {'status': 'binary', 'docs_file': str(docs_file)}

            # Read text file
            try:
                with open(self.repo_root / rel_path, 'r', encoding='utf-8', errors='ignore') as f:
                    source_content = f.read()
            except Exception as e:
                self.verification_issues.append(f"Could not read {rel_path}: {e}")
                return {'status': 'unreadable', 'error': str(e)}

            # Extract information
            keywords = self.extract_keywords(source_content, rel_path)
            structure = self.analyze_code_structure(source_content, rel_path)
            related = self.find_related_files(rel_path, source_content)

            # Store keywords globally
            for kw, info in keywords.items():
                self.all_keywords[kw].append({
                    'file': rel_path,
                    'type': info['type'],
                    'line': info['line'],
                    'description': info['description']
                })

            # Calculate metrics
            lines = source_content.count('\n') + 1
            words = len(source_content.split())

            # Build documentation
            doc_content = f"""# {rel_path} - Documentation

## File Metadata
- **Path**: `{rel_path}`
- **Type**: {file_info['extension'] or 'Text file'}
- **Size**: {file_info['size']:,} bytes
- **Lines**: {lines:,}
- **Words**: ~{words:,}
- **Last Modified**: See git history

---

## Original Source Code

```{self.get_language_hint(rel_path)}
{source_content}
```

---

## High-Level Overview

"""

            # Add overview based on file type
            if rel_path.endswith('.py'):
                doc_content += f"""This Python module is part of the SuperAGI system. It contains:
- **{len(structure['classes'])}** class(es)
- **{len(structure['functions'])}** function(s)
- **{len(structure['imports'])}** import statement(s)
- **{len(structure['constants'])}** constant(s)

"""
            elif rel_path.endswith(('.yaml', '.yml', '.json')):
                doc_content += f"""This configuration file defines settings for the SuperAGI system.
- **Format**: {'YAML' if 'yaml' in rel_path or 'yml' in rel_path else 'JSON'}
- **Configuration Keys**: {len(keywords)}

"""
            elif rel_path.endswith('.md'):
                doc_content += f"""This Markdown document provides documentation or information.
- **Sections**: Likely contains multiple sections (see source)

"""
            else:
                doc_content += f"""This file is part of the SuperAGI repository infrastructure.
- **Purpose**: See content analysis below

"""

            # Detailed walkthrough
            doc_content += """---

## Detailed Walkthrough

"""

            # Imports section
            if structure['imports']:
                doc_content += """### Imports and Dependencies

"""
                for imp in structure['imports'][:20]:  # Limit to first 20
                    doc_content += f"- `{imp}`\n"
                if len(structure['imports']) > 20:
                    doc_content += f"\n...and {len(structure['imports']) - 20} more imports.\n"
                doc_content += "\n"

            # Classes section
            if structure['classes']:
                doc_content += """### Classes

"""
                for cls in structure['classes'][:15]:  # Limit display
                    doc_content += f"""#### `{cls['name']}` (line {cls['line']})

{cls['docstring']}

"""
                if len(structure['classes']) > 15:
                    doc_content += f"...and {len(structure['classes']) - 15} more classes.\n\n"

            # Functions section
            if structure['functions']:
                doc_content += """### Functions

"""
                for func in structure['functions'][:20]:  # Limit display
                    doc_content += f"""#### `{func['name']}({func['params']})` (line {func['line']})

{func['docstring']}

"""
                if len(structure['functions']) > 20:
                    doc_content += f"...and {len(structure['functions']) - 20} more functions.\n\n"

            # Constants section
            if structure['constants']:
                doc_content += """### Constants

"""
                for const in structure['constants'][:15]:
                    doc_content += f"- `{const['name']}` = `{const['value']}` (line {const['line']})\n"
                if len(structure['constants']) > 15:
                    doc_content += f"\n...and {len(structure['constants']) - 15} more constants.\n"
                doc_content += "\n"

            # Examples and usage
            doc_content += """---

## Usage Examples

"""

            if rel_path.endswith('.py'):
                doc_content += f"""To use this module in your code:

```python
# Import the module
from {rel_path.replace('/', '.').replace('.py', '')} import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

"""
            else:
                doc_content += """See the source code above for usage details and configuration options.

"""

            # Performance and security notes
            doc_content += """---

## Performance & Security Notes

"""

            # Basic security checks
            security_notes = []
            if 'password' in source_content.lower() or 'secret' in source_content.lower() or 'api_key' in source_content.lower():
                security_notes.append("⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.")

            if 'eval(' in source_content or 'exec(' in source_content:
                security_notes.append("⚠️ Uses `eval()` or `exec()` which can be a security risk if used with untrusted input.")

            if 'subprocess' in source_content or 'os.system' in source_content:
                security_notes.append("⚠️ Executes system commands - ensure input validation to prevent command injection.")

            if 'sql' in source_content.lower() and ('execute' in source_content.lower() or 'query' in source_content.lower()):
                security_notes.append("⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.")

            if security_notes:
                for note in security_notes:
                    doc_content += f"{note}\n\n"
            else:
                doc_content += "No specific security concerns identified in automated analysis.\n\n"

            # Performance notes
            if file_info['size'] > 1024 * 100:  # >100KB
                doc_content += f"**Performance**: Large file ({file_info['size']/(1024*1024):.2f} MB) - consider optimization if loaded frequently.\n\n"

            # Related files
            doc_content += """---

## Related Files

"""
            if related:
                for rel_file in related[:10]:
                    # Create relative link
                    doc_content += f"- [{rel_file}](../{rel_file.replace('/', '_')}_docs.md)\n"
            else:
                doc_content += "No directly related files identified through import analysis.\n"

            doc_content += "\n"

            # Tests and how to run
            doc_content += """---

## Tests & Verification

"""

            if 'test' in rel_path.lower():
                doc_content += """This is a test file. Run it with:

```bash
pytest {rel_path}
```

"""
            elif rel_path.endswith('.py'):
                test_file = rel_path.replace('.py', '_test.py')
                if (self.repo_root / test_file).exists():
                    doc_content += f"""Tests for this module may be found in:
- `{test_file}`

Run with: `pytest {test_file}`

"""
                else:
                    doc_content += """No dedicated test file identified. Consider adding tests for this module.

"""
            else:
                doc_content += "Testing guidelines depend on the file type and usage context.\n\n"

            # Footer
            doc_content += """---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: """ + datetime.utcnow().isoformat() + "Z\n"

            # Write documentation
            with open(docs_file, 'w', encoding='utf-8') as f:
                f.write(doc_content)

            return {
                'status': 'success',
                'docs_file': str(docs_file),
                'keywords': len(keywords),
                'lines': lines,
                'words': words
            }

        except Exception as e:
            self.verification_issues.append(f"Error processing {rel_path}: {str(e)}")
            traceback.print_exc()
            return {'status': 'error', 'error': str(e)}

    def generate_file_keywords(self, file_info):
        """Generate keyword index for a single file"""
        file_path = file_info['path']
        rel_path = file_path.lstrip('./')

        doc_path = self.docs_dir / rel_path
        kw_file = doc_path.parent / f"{doc_path.name}_kw.md"

        try:
            # Skip binary files
            if file_info['is_binary']:
                return {'status': 'binary_skip'}

            # Read file
            try:
                with open(self.repo_root / rel_path, 'r', encoding='utf-8', errors='ignore') as f:
                    source_content = f.read()
            except:
                return {'status': 'unreadable'}

            # Extract keywords
            keywords = self.extract_keywords(source_content, rel_path)

            # Build keyword document
            kw_content = f"""# {rel_path} - Keyword Index

**Total Keywords**: {len(keywords)}

---

"""

            # Sort keywords alphabetically
            sorted_keywords = sorted(keywords.items(), key=lambda x: x[0].lower())

            # Group by first letter
            current_letter = None
            for kw, info in sorted_keywords:
                first_letter = kw[0].upper()
                if first_letter != current_letter:
                    current_letter = first_letter
                    kw_content += f"\n## {current_letter}\n\n"

                # Link to docs file
                docs_link = f"{doc_path.name}_docs.md#line-{info['line']}"
                kw_content += f"### `{kw}`\n\n"
                kw_content += f"- **Type**: {info['type']}\n"
                kw_content += f"- **Line**: {info['line']}\n"
                kw_content += f"- **Description**: {info['description']}\n"
                kw_content += f"- **Source**: [{rel_path}]({doc_path.name}_docs.md)\n\n"

            # Write keyword index
            with open(kw_file, 'w', encoding='utf-8') as f:
                f.write(kw_content)

            return {'status': 'success', 'kw_file': str(kw_file), 'count': len(keywords)}

        except Exception as e:
            self.verification_issues.append(f"Error generating keywords for {rel_path}: {str(e)}")
            return {'status': 'error', 'error': str(e)}

    def get_language_hint(self, file_path):
        """Get language hint for code blocks"""
        ext_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.jsx': 'javascript',
            '.ts': 'typescript',
            '.tsx': 'typescript',
            '.yaml': 'yaml',
            '.yml': 'yaml',
            '.json': 'json',
            '.sh': 'bash',
            '.bat': 'batch',
            '.md': 'markdown',
            '.html': 'html',
            '.css': 'css',
            '.sql': 'sql',
            '.xml': 'xml',
        }
        ext = Path(file_path).suffix.lower()
        return ext_map.get(ext, '')

    def process_all_files(self):
        """Process all files in the repository"""
        print(f"Processing {len(self.manifest['files'])} files...")

        stats = {
            'processed': 0,
            'skipped': 0,
            'errors': 0,
            'docs_created': 0,
            'kw_created': 0
        }

        for i, file_info in enumerate(self.manifest['files']):
            file_path = file_info['path']

            if not self.should_process(file_path):
                stats['skipped'] += 1
                continue

            print(f"[{i+1}/{len(self.manifest['files'])}] Processing: {file_path}")

            # Generate docs
            doc_result = self.generate_file_docs(file_info)
            if doc_result['status'] in ['success', 'binary']:
                stats['docs_created'] += 1
            elif doc_result['status'] == 'error':
                stats['errors'] += 1

            # Generate keywords
            kw_result = self.generate_file_keywords(file_info)
            if kw_result['status'] == 'success':
                stats['kw_created'] += 1

            # Log progress
            self.log_progress(file_path)
            stats['processed'] += 1

            # Progress update every 50 files
            if (i + 1) % 50 == 0:
                print(f"Progress: {stats['processed']} processed, {stats['docs_created']} docs, {stats['kw_created']} keywords")

        print(f"\nFile processing complete!")
        print(f"Processed: {stats['processed']}, Docs: {stats['docs_created']}, Keywords: {stats['kw_created']}, Errors: {stats['errors']}")

        return stats

# Main execution
if __name__ == '__main__':
    generator = RepoDocGenerator()
    stats = generator.process_all_files()

    # Save stats
    with open('docs/.file_processing_stats.json', 'w') as f:
        json.dump(stats, f, indent=2)
