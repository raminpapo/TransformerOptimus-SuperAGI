#!/usr/bin/env python3
"""
Generate global indexes: keywords.md, index.md, comprehensive_book.md
"""

import os
import json
from pathlib import Path
from collections import defaultdict
from datetime import datetime

class GlobalIndexBuilder:
    def __init__(self, repo_root='.', docs_dir='./docs'):
        self.repo_root = Path(repo_root)
        self.docs_dir = Path(docs_dir)

        # Load manifest
        with open(self.docs_dir / 'manifest.json', 'r') as f:
            self.manifest = json.load(f)

    def build_global_keywords(self):
        """Build global keywords.md from all keyword files"""
        print("Building global keywords index...")

        keywords = defaultdict(list)

        # Collect all keywords from all _kw.md files
        for kw_file in self.docs_dir.rglob('*_kw.md'):
            rel_path = kw_file.relative_to(self.docs_dir)
            source_file = str(rel_path).replace('_kw.md', '')

            try:
                with open(kw_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                    # Parse keywords (simplified extraction)
                    lines = content.split('\n')
                    current_kw = None
                    current_type = None

                    for line in lines:
                        if line.startswith('### `'):
                            # Extract keyword
                            current_kw = line.split('`')[1]
                        elif current_kw and '**Type**:' in line:
                            current_type = line.split('**Type**:')[1].strip()
                        elif current_kw and '**Description**:' in line:
                            desc = line.split('**Description**:')[1].strip()
                            keywords[current_kw].append({
                                'file': source_file,
                                'type': current_type or 'unknown',
                                'description': desc,
                                'doc_link': str(rel_path).replace('_kw.md', '_docs.md')
                            })
                            current_kw = None
                            current_type = None
            except Exception as e:
                print(f"Error reading {kw_file}: {e}")

        # Build keywords.md
        content = f"""# SuperAGI Repository - Global Keyword Index

**Total unique keywords**: {len(keywords)}

This document provides a comprehensive A-Z index of all keywords, identifiers, classes, functions, and concepts found throughout the SuperAGI repository.

**Generated**: {datetime.utcnow().isoformat()}Z

---

## How to Use This Index

- Keywords are organized alphabetically
- Each keyword shows where it appears in the codebase
- Click on file links to view detailed documentation
- Keywords are categorized by type (class, function, identifier, etc.)

---

"""

        # Sort keywords
        sorted_keywords = sorted(keywords.items(), key=lambda x: x[0].lower())

        # Group by letter
        current_letter = None
        keyword_count = 0

        for kw, occurrences in sorted_keywords:
            first_letter = kw[0].upper() if kw else 'Other'

            if first_letter != current_letter:
                current_letter = first_letter
                content += f"\n## {current_letter}\n\n"

            content += f"### `{kw}`\n\n"
            content += f"**Occurrences**: {len(occurrences)}\n\n"

            # Show up to 10 occurrences
            for occ in occurrences[:10]:
                content += f"- **{occ['type']}** in [{occ['file']}]({occ['doc_link']}): {occ.get('description', 'No description')}\n"

            if len(occurrences) > 10:
                content += f"\n_...and {len(occurrences) - 10} more occurrences._\n"

            content += "\n"
            keyword_count += 1

            # Progress indicator
            if keyword_count % 100 == 0:
                print(f"  Processed {keyword_count} keywords...")

        # Write keywords.md
        keywords_file = self.docs_dir / 'keywords.md'
        with open(keywords_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Global keywords index created: {keyword_count} keywords")
        return str(keywords_file)

    def build_root_index(self):
        """Build root index.md"""
        print("Building root index...")

        # Collect folder stats
        with open(self.docs_dir / '.folder_processing_stats.json', 'r') as f:
            folder_stats = json.load(f)

        with open(self.docs_dir / '.file_processing_stats.json', 'r') as f:
            file_stats = json.load(f)

        content = f"""# SuperAGI Repository - Complete Documentation

Welcome to the comprehensive documentation for the SuperAGI repository. This documentation was automatically generated from the source code and provides detailed information about every file, folder, and component.

**Repository**: TransformerOptimus/SuperAGI
**Commit**: {self.manifest['commit_sha']}
**Generated**: {datetime.utcnow().isoformat()}Z

---

## Documentation Statistics

- **Total Files Documented**: {file_stats['docs_created']:,}
- **Keyword Indexes Created**: {file_stats['kw_created']:,}
- **Folders Indexed**: {folder_stats['folders_processed']}
- **Total Repository Files**: {self.manifest['stats']['total_files']:,}
- **Text Files**: {self.manifest['stats']['text_files']:,}
- **Binary Files**: {self.manifest['stats']['binary_files']:,}

---

## Quick Navigation

### Core Documentation
- [Comprehensive Book](comprehensive_book.md) - Complete repository documentation in book format
- [Global Keyword Index](keywords.md) - A-Z index of all keywords and identifiers
- [Verification Report](verification_report.md) - Validation and quality checks
- [Documentation README](README.md) - How to use and extend this documentation

### Root Directory
- [Root Folder Index](index.md) - Files in repository root
- [Root Documentation](doc.md) - Overview of root directory

---

## Directory Structure

### Main Application (`superagi/`)
- [superagi/](superagi/index.md) - Main application package
  - [agent/](superagi/agent/index.md) - Agent execution engine and workflows
  - [models/](superagi/models/index.md) - Database models and ORM
  - [tools/](superagi/tools/index.md) - Tool integrations
  - [controllers/](superagi/controllers/index.md) - API controllers
  - [llms/](superagi/llms/index.md) - LLM integrations
  - [vector_store/](superagi/vector_store/index.md) - Vector database integrations
  - [vector_embeddings/](superagi/vector_embeddings/index.md) - Embedding implementations
  - [resource_manager/](superagi/resource_manager/index.md) - Resource management
  - [helper/](superagi/helper/index.md) - Utility functions
  - [config/](superagi/config/index.md) - Configuration management
  - [apm/](superagi/apm/index.md) - Analytics and monitoring

### Testing (`tests/`)
- [tests/](tests/index.md) - Test suite
  - [unit_tests/](tests/unit_tests/index.md) - Unit tests
  - [integration_tests/](tests/integration_tests/index.md) - Integration tests

### Tools Directory (`superagi/tools/`)
- [jira/](superagi/tools/jira/index.md) - Jira integration
- [github/](superagi/tools/github/index.md) - GitHub operations
- [google_calendar/](superagi/tools/google_calendar/index.md) - Google Calendar
- [email/](superagi/tools/email/index.md) - Email operations
- [file/](superagi/tools/file/index.md) - File operations
- [code/](superagi/tools/code/index.md) - Code generation and analysis
- [image_generation/](superagi/tools/image_generation/index.md) - Image generation
- [slack/](superagi/tools/slack/index.md) - Slack integration
- [twitter/](superagi/tools/twitter/index.md) - Twitter integration
- [instagram_tool/](superagi/tools/instagram_tool/index.md) - Instagram integration
- [google_search/](superagi/tools/google_search/index.md) - Google Search
- [duck_duck_go/](superagi/tools/duck_duck_go/index.md) - DuckDuckGo Search
- [webscaper/](superagi/tools/webscaper/index.md) - Web scraping
- [searx/](superagi/tools/searx/index.md) - Searx search
- [apollo/](superagi/tools/apollo/index.md) - Apollo integration
- [knowledge_search/](superagi/tools/knowledge_search/index.md) - Knowledge base search
- [resource/](superagi/tools/resource/index.md) - Resource tools
- [thinking/](superagi/tools/thinking/index.md) - Thinking/reasoning tools

### Infrastructure
- [migrations/](migrations/index.md) - Database migrations
- [nginx/](nginx/index.md) - Web server configuration
- [.github/](.github/index.md) - GitHub configuration

---

## Key Files

### Entry Points
- [main.py](main.py_docs.md) - Main application entry point
- [ui.py](ui.py_docs.md) - UI entry point
- [worker.py](superagi/worker.py_docs.md) - Background worker

### Configuration
- [config.py](superagi/config/config.py_docs.md) - Configuration management
- [docker-compose.yaml](docker-compose.yaml_docs.md) - Docker orchestration
- [requirements.txt](requirements.txt_docs.md) - Python dependencies

### Core Components
- [Agent Models](superagi/models/agent.py_docs.md)
- [Agent Execution](superagi/models/agent_execution.py_docs.md)
- [Tool Manager](superagi/tool_manager.py_docs.md)
- [Base Tool](superagi/tools/base_tool.py_docs.md)

---

## How to Navigate This Documentation

1. **Browse by Folder**: Use the directory structure above to navigate to specific modules
2. **Search by Keyword**: Use the [Global Keyword Index](keywords.md) to find specific classes, functions, or concepts
3. **Read the Book**: The [Comprehensive Book](comprehensive_book.md) provides a linear reading experience
4. **Check Verification**: See the [Verification Report](verification_report.md) for any issues or limitations

---

## Documentation Format

Each file has:
- **`*_docs.md`**: Detailed documentation with source code, analysis, and examples
- **`*_kw.md`**: Keyword index for quick reference

Each folder has:
- **`index.md`**: File listing and navigation
- **`doc.md`**: Narrative documentation and context
- **`sub.md`**: Aggregated keywords from all files

---

## Additional Resources

- [Repository README](../README.MD) - Original repository documentation
- [Contributing Guide](../CONTRIBUTING.md) - How to contribute
- [Code of Conduct](../CODE_OF_CONDUCT.md) - Community guidelines

---

## Metadata

- **Generator Version**: {self.manifest['generator_version']}
- **Scan Timestamp**: {self.manifest['scan_timestamp']}
- **Repository Fingerprint**: {self.manifest['commit_sha'][:12]}

---

*This documentation is automatically generated and kept up-to-date with the repository source code.*
"""

        # Write index.md
        index_file = self.docs_dir / 'index.md'
        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Root index created: {index_file}")
        return str(index_file)

    def build_comprehensive_book(self):
        """Build comprehensive_book.md by stitching together documentation"""
        print("Building comprehensive book...")

        content = f"""# SuperAGI Repository - Comprehensive Documentation Book

**Complete Repository Documentation**

This document provides a comprehensive, linear reading experience of the entire SuperAGI repository. It combines folder documentation, file summaries, and key insights into a single cohesive book.

**Repository**: TransformerOptimus/SuperAGI
**Commit**: {self.manifest['commit_sha']}
**Generated**: {datetime.utcnow().isoformat()}Z

---

# Table of Contents

1. [Introduction](#introduction)
2. [Repository Overview](#repository-overview)
3. [Core Architecture](#core-architecture)
4. [Main Modules](#main-modules)
5. [Tools and Integrations](#tools-and-integrations)
6. [Testing Infrastructure](#testing-infrastructure)
7. [Deployment and Configuration](#deployment-and-configuration)
8. [Appendices](#appendices)

---

# Introduction

## About SuperAGI

SuperAGI is an autonomous AI agent framework that enables the creation, deployment, and management of AI agents. This documentation provides a complete reference for understanding and working with the SuperAGI codebase.

## Documentation Structure

This book is organized into logical sections:
- **Repository Overview**: High-level architecture and organization
- **Core Modules**: Detailed documentation of main application components
- **Tools**: Integration documentation for external services
- **Testing**: Test infrastructure and coverage
- **Deployment**: Docker, configuration, and deployment guides

---

# Repository Overview

"""

        # Read root doc.md
        root_doc = self.docs_dir / 'doc.md'
        if root_doc.exists():
            with open(root_doc, 'r', encoding='utf-8') as f:
                content += f.read() + "\n\n"

        content += """---

# Core Architecture

"""

        # Add key architectural folders
        key_folders = [
            ('superagi', 'Main Application Package'),
            ('superagi/models', 'Data Models and Database'),
            ('superagi/agent', 'Agent Execution Engine'),
            ('superagi/tools', 'Tool Integrations'),
            ('superagi/llms', 'LLM Integrations'),
            ('superagi/controllers', 'API Controllers'),
        ]

        for folder, title in key_folders:
            content += f"## {title}\n\n"

            doc_file = self.docs_dir / folder / 'doc.md'
            if doc_file.exists():
                with open(doc_file, 'r', encoding='utf-8') as f:
                    folder_content = f.read()
                    # Remove the title line if it exists
                    lines = folder_content.split('\n')
                    if lines and lines[0].startswith('#'):
                        lines = lines[1:]
                    content += '\n'.join(lines) + "\n\n"

            content += "---\n\n"

        # Add tools section
        content += """# Tools and Integrations

SuperAGI provides a wide range of tool integrations:

"""

        tools_folder = self.docs_dir / 'superagi' / 'tools'
        if tools_folder.exists():
            for tool_dir in sorted(tools_folder.iterdir()):
                if tool_dir.is_dir() and (tool_dir / 'doc.md').exists():
                    tool_name = tool_dir.name
                    content += f"## {tool_name}\n\n"

                    with open(tool_dir / 'doc.md', 'r', encoding='utf-8') as f:
                        tool_content = f.read()
                        lines = tool_content.split('\n')
                        if lines and lines[0].startswith('#'):
                            lines = lines[1:]
                        # Truncate to first 1000 chars for book
                        truncated = '\n'.join(lines)[:1000]
                        content += truncated + "\n\n_[See full documentation for details]_\n\n"

        # Testing section
        content += """---

# Testing Infrastructure

"""

        tests_doc = self.docs_dir / 'tests' / 'doc.md'
        if tests_doc.exists():
            with open(tests_doc, 'r', encoding='utf-8') as f:
                content += f.read() + "\n\n"

        # Deployment section
        content += """---

# Deployment and Configuration

## Docker Configuration

SuperAGI uses Docker for containerization and deployment. See the docker-compose configurations for details.

## Environment Configuration

Configuration is managed through environment variables and YAML configuration files.

---

# Appendices

## Appendix A: File Statistics

"""

        with open(self.docs_dir / '.file_processing_stats.json', 'r') as f:
            file_stats = json.load(f)

        content += f"""
- Total files processed: {file_stats['processed']}
- Documentation files created: {file_stats['docs_created']}
- Keyword indexes created: {file_stats['kw_created']}
- Processing errors: {file_stats['errors']}

## Appendix B: Directory Structure

See the [Global Index](index.md) for complete directory structure.

## Appendix C: Keyword Index

See the [Global Keyword Index](keywords.md) for a complete A-Z reference.

---

# Conclusion

This comprehensive documentation provides complete coverage of the SuperAGI repository. For the most up-to-date information, refer to the source code and git history.

**End of Documentation Book**

---

*Generated automatically by the World's Best Repo Book Generator*
"""

        # Write comprehensive_book.md
        book_file = self.docs_dir / 'comprehensive_book.md'
        with open(book_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Comprehensive book created: {book_file}")
        print(f"Book size: {len(content):,} characters")

        return str(book_file)

    def build_all(self):
        """Build all global indexes"""
        stats = {
            'keywords_file': self.build_global_keywords(),
            'index_file': self.build_root_index(),
            'book_file': self.build_comprehensive_book()
        }

        return stats

# Main execution
if __name__ == '__main__':
    builder = GlobalIndexBuilder()
    stats = builder.build_all()

    print("\nGlobal indexes complete!")
    print(json.dumps(stats, indent=2))

    with open('docs/.global_indexes_stats.json', 'w') as f:
        json.dump(stats, f, indent=2)
