#!/usr/bin/env python3
"""
Generate folder indexes, doc.md, and sub.md for all directories
"""

import os
import json
from pathlib import Path
from collections import defaultdict

class FolderIndexGenerator:
    def __init__(self, repo_root='.', docs_dir='./docs'):
        self.repo_root = Path(repo_root)
        self.docs_dir = Path(docs_dir)

        # Load manifest
        with open(self.docs_dir / 'manifest.json', 'r') as f:
            self.manifest = json.load(f)

        # Build folder structure
        self.folders = defaultdict(lambda: {'files': [], 'subdirs': set()})
        self.build_folder_structure()

    def build_folder_structure(self):
        """Build a map of folders to their contents"""
        all_paths = set()

        for file_info in self.manifest['files']:
            path = Path(file_info['path'].lstrip('./'))
            all_paths.add(path)

            # Track parent folders
            current = path.parent
            while current != Path('.'):
                all_paths.add(current)
                current = current.parent

        # Organize files and subdirs
        for file_info in self.manifest['files']:
            path = Path(file_info['path'].lstrip('./'))
            parent = path.parent if path.parent != Path('.') else Path('.')

            self.folders[str(parent)]['files'].append({
                'name': path.name,
                'path': str(path),
                'is_binary': file_info.get('is_binary', False),
                'size': file_info.get('size', 0)
            })

        # Track subdirectories
        for path in all_paths:
            if path.is_dir() or '.' not in str(path).split('/')[-1]:
                parent = path.parent if path != Path('.') else None
                if parent and parent != Path('.'):
                    self.folders[str(parent)]['subdirs'].add(str(path))

    def get_folder_description(self, folder_path):
        """Generate a description for a folder based on its contents"""
        folder = str(folder_path)

        descriptions = {
            '.': 'Root directory of the SuperAGI repository containing the main application code, configuration files, and documentation.',
            'superagi': 'Main SuperAGI application package containing core functionality, models, tools, and agents.',
            'superagi/models': 'Database models and ORM definitions for the SuperAGI application.',
            'superagi/tools': 'Tool integrations and implementations for various external services and functionality.',
            'superagi/agent': 'Agent execution engine, prompts, and workflow management.',
            'superagi/llms': 'Large Language Model integrations and interfaces.',
            'superagi/controllers': 'API controllers and request handlers for the FastAPI application.',
            'superagi/helper': 'Utility functions and helper modules used throughout the application.',
            'superagi/vector_store': 'Vector database integrations for embeddings and semantic search.',
            'superagi/vector_embeddings': 'Vector embedding implementations for different providers.',
            'superagi/resource_manager': 'Resource and document management functionality.',
            'migrations': 'Database migration scripts for schema evolution.',
            'tests': 'Test suite for the SuperAGI application.',
            'tests/unit_tests': 'Unit tests organized by module.',
            '.github': 'GitHub-specific configuration including workflows and templates.',
            'nginx': 'Nginx web server configuration files.',
            'workspace': 'Workspace directory for agent file operations.',
        }

        # Try to find a description
        if folder in descriptions:
            return descriptions[folder]

        # Generate generic description based on folder name
        folder_name = Path(folder).name
        parent_name = Path(folder).parent.name if Path(folder).parent != Path('.') else ''

        if 'test' in folder.lower():
            return f"Tests for the {parent_name} module."
        elif 'tool' in folder.lower():
            return f"Tool implementation: {folder_name}"
        elif 'model' in folder.lower():
            return f"Data models: {folder_name}"
        elif 'controller' in folder.lower():
            return f"API controller: {folder_name}"
        else:
            return f"Module containing {folder_name} functionality."

    def generate_folder_index(self, folder_path):
        """Generate index.md for a folder"""
        folder = str(folder_path)
        folder_data = self.folders[folder]

        # Create docs folder path
        docs_folder = self.docs_dir / folder if folder != '.' else self.docs_dir
        docs_folder.mkdir(parents=True, exist_ok=True)

        index_file = docs_folder / 'index.md'

        content = f"""# Index: {folder if folder != '.' else 'Root'}

## Overview
{self.get_folder_description(folder)}

**Location**: `{folder if folder != '.' else '/'}`

---

## Contents

"""

        # List subdirectories
        if folder_data['subdirs']:
            content += "### Subdirectories\n\n"
            for subdir in sorted(folder_data['subdirs']):
                subdir_name = Path(subdir).name
                rel_link = f"{subdir_name}/index.md"
                content += f"- [{subdir_name}/]({rel_link})\n"
            content += "\n"

        # List files
        if folder_data['files']:
            content += "### Files\n\n"

            # Group by type
            text_files = [f for f in folder_data['files'] if not f['is_binary']]
            binary_files = [f for f in folder_data['files'] if f['is_binary']]

            if text_files:
                content += "**Source/Text Files:**\n\n"
                for file_info in sorted(text_files, key=lambda x: x['name']):
                    doc_link = f"{file_info['name']}_docs.md"
                    size_kb = file_info['size'] / 1024
                    content += f"- [{file_info['name']}]({doc_link}) ({size_kb:.1f} KB)\n"
                content += "\n"

            if binary_files:
                content += "**Binary Files:**\n\n"
                for file_info in sorted(binary_files, key=lambda x: x['name']):
                    doc_link = f"{file_info['name']}_docs.md"
                    size_kb = file_info['size'] / 1024
                    content += f"- [{file_info['name']}]({doc_link}) ({size_kb:.1f} KB)\n"
                content += "\n"

        # Navigation
        content += "---\n\n## Navigation\n\n"
        if folder != '.':
            parent = str(Path(folder).parent) if str(Path(folder).parent) != '.' else ''
            if parent:
                content += f"- [Parent Directory](../{Path(folder).parent.name}/index.md)\n"
            else:
                content += "- [Root Directory](../index.md)\n"
        content += "- [Repository Documentation Home](../index.md)\n"

        # Write file
        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(content)

        return str(index_file)

    def generate_folder_doc(self, folder_path):
        """Generate doc.md with narrative context for a folder"""
        folder = str(folder_path)
        folder_data = self.folders[folder]

        docs_folder = self.docs_dir / folder if folder != '.' else self.docs_dir
        doc_file = docs_folder / 'doc.md'

        content = f"""# {folder if folder != '.' else 'SuperAGI Repository'} - Documentation

## Overview
{self.get_folder_description(folder)}

---

## Purpose and Role

"""

        # Add context based on folder type
        folder_name = Path(folder).name if folder != '.' else 'root'

        if folder == '.':
            content += """The root directory contains the main entry points for the SuperAGI application:
- Application configuration files
- Docker orchestration files
- Main Python entry points
- Build and deployment scripts

"""
        elif 'models' in folder:
            content += """This directory contains database model definitions using SQLAlchemy ORM.

**Key Concepts:**
- Database schema definitions
- Relationships between entities
- Model validation and constraints
- Migration support

"""
        elif 'tools' in folder:
            content += """This directory contains tool implementations that agents can use.

**Key Concepts:**
- Tool interface implementations
- External API integrations
- Tool configuration and validation
- Input/output handling

"""
        elif 'agent' in folder:
            content += """This directory contains the agent execution engine and workflow management.

**Key Concepts:**
- Agent lifecycle management
- Task queue and execution
- Prompt engineering
- Tool selection and execution

"""
        elif 'controllers' in folder:
            content += """This directory contains FastAPI controllers for the REST API.

**Key Concepts:**
- HTTP request handling
- Request validation
- Response serialization
- Authentication and authorization

"""
        elif 'test' in folder.lower():
            content += """This directory contains test files.

**Key Concepts:**
- Unit testing
- Integration testing
- Mock objects and fixtures
- Test coverage

"""
        else:
            content += f"""This module provides specific functionality for the SuperAGI system.

**Location in Architecture:** {folder}

"""

        # File summary
        content += "---\n\n## Files in This Directory\n\n"

        file_count = len(folder_data['files'])
        text_count = len([f for f in folder_data['files'] if not f['is_binary']])
        binary_count = len([f for f in folder_data['files'] if f['is_binary']])

        content += f"- Total files: {file_count}\n"
        content += f"- Text/source files: {text_count}\n"
        content += f"- Binary files: {binary_count}\n\n"

        if text_count > 0:
            content += "**Notable Files:**\n\n"
            # List up to 10 most important files
            important_files = sorted(folder_data['files'], key=lambda x: x['size'], reverse=True)[:10]
            for file_info in important_files:
                if not file_info['is_binary']:
                    content += f"- `{file_info['name']}` - [{file_info['size']:,} bytes]\n"
            content += "\n"

        # Subdirectories
        if folder_data['subdirs']:
            content += "---\n\n## Subdirectories\n\n"
            for subdir in sorted(folder_data['subdirs']):
                subdir_name = Path(subdir).name
                content += f"- `{subdir_name}/` - {self.get_folder_description(subdir)}\n"
            content += "\n"

        # Related folders
        content += "---\n\n## Related Documentation\n\n"
        content += "- [Folder Index](index.md) - Complete file listing\n"
        content += "- [Keyword Index](sub.md) - All keywords from this folder\n"
        content += "- [Repository Home](../index.md)\n"

        # Write file
        with open(doc_file, 'w', encoding='utf-8') as f:
            f.write(content)

        return str(doc_file)

    def generate_folder_keywords(self, folder_path):
        """Generate sub.md with merged keywords from all files in folder tree"""
        folder = str(folder_path)
        docs_folder = self.docs_dir / folder if folder != '.' else self.docs_dir
        sub_file = docs_folder / 'sub.md'

        # Collect all keyword files in this folder
        keywords = defaultdict(list)

        for kw_file in docs_folder.glob('*_kw.md'):
            try:
                with open(kw_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                    # Parse keywords (simplified extraction)
                    lines = content.split('\n')
                    current_kw = None
                    for line in lines:
                        if line.startswith('### `'):
                            # Extract keyword
                            current_kw = line.split('`')[1]
                        elif current_kw and '**Description**:' in line:
                            desc = line.split('**Description**:')[1].strip()
                            keywords[current_kw].append({
                                'description': desc,
                                'file': kw_file.name.replace('_kw.md', '')
                            })
            except Exception as e:
                print(f"Error reading {kw_file}: {e}")

        # Build sub.md
        content = f"""# {folder if folder != '.' else 'Root'} - Keyword Index

**Total unique keywords**: {len(keywords)}

This document aggregates all keywords found in files within this directory.

---

"""

        # Sort keywords alphabetically
        sorted_keywords = sorted(keywords.items(), key=lambda x: x[0].lower())

        # Group by letter
        current_letter = None
        for kw, occurrences in sorted_keywords:
            first_letter = kw[0].upper() if kw else 'Other'

            if first_letter != current_letter:
                current_letter = first_letter
                content += f"\n## {current_letter}\n\n"

            content += f"### `{kw}`\n\n"
            content += f"Found in {len(occurrences)} file(s):\n\n"

            for occ in occurrences[:5]:  # Limit to first 5 occurrences
                content += f"- {occ['file']}: {occ.get('description', 'No description')}\n"

            if len(occurrences) > 5:
                content += f"\n...and {len(occurrences) - 5} more occurrences.\n"

            content += "\n"

        # Write file
        with open(sub_file, 'w', encoding='utf-8') as f:
            f.write(content)

        return str(sub_file)

    def process_all_folders(self):
        """Process all folders"""
        stats = {
            'folders_processed': 0,
            'indexes_created': 0,
            'docs_created': 0,
            'subs_created': 0
        }

        all_folders = sorted(self.folders.keys())

        print(f"Processing {len(all_folders)} folders...")

        for folder in all_folders:
            print(f"Processing folder: {folder}")

            # Generate index.md
            self.generate_folder_index(folder)
            stats['indexes_created'] += 1

            # Generate doc.md
            self.generate_folder_doc(folder)
            stats['docs_created'] += 1

            # Generate sub.md
            self.generate_folder_keywords(folder)
            stats['subs_created'] += 1

            stats['folders_processed'] += 1

        print(f"\nFolder processing complete!")
        print(f"Folders: {stats['folders_processed']}, Indexes: {stats['indexes_created']}, Docs: {stats['docs_created']}, Subs: {stats['subs_created']}")

        return stats

# Main execution
if __name__ == '__main__':
    generator = FolderIndexGenerator()
    stats = generator.process_all_folders()

    with open('docs/.folder_processing_stats.json', 'w') as f:
        json.dump(stats, f, indent=2)
