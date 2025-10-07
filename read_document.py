#!/usr/bin/env python3
"""
Read and display OCR documents
"""

import os
import sys
from pathlib import Path

def list_documents(directory="clean_text_output"):
    """List all available documents"""
    if not os.path.exists(directory):
        print(f"Directory {directory} not found!")
        return []
    
    files = list(Path(directory).glob("*.txt"))
    return sorted(files)

def display_document(file_path, max_lines=None):
    """Display a document with optional line limit"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        
        if max_lines:
            lines = lines[:max_lines]
            if len(content.split('\n')) > max_lines:
                print(f"\n... (showing first {max_lines} lines, document has {len(content.split('\n'))} total lines)")
        
        for i, line in enumerate(lines, 1):
            print(f"{i:3d}| {line}")
    
    except Exception as e:
        print(f"Error reading {file_path}: {e}")

def main():
    """Interactive document reader"""
    print("📖 OCR Document Reader")
    print("=" * 50)
    
    # List available documents
    documents = list_documents()
    
    if not documents:
        print("No documents found in clean_text_output directory")
        return
    
    print(f"Found {len(documents)} documents:")
    for i, doc in enumerate(documents, 1):
        print(f"{i:2d}. {doc.name}")
    
    while True:
        try:
            choice = input(f"\nEnter document number (1-{len(documents)}) or 'list' to see list again, or 'quit': ").strip()
            
            if choice.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if choice.lower() == 'list':
                print(f"\nAvailable documents:")
                for i, doc in enumerate(documents, 1):
                    print(f"{i:2d}. {doc.name}")
                continue
            
            try:
                doc_num = int(choice)
                if 1 <= doc_num <= len(documents):
                    selected_doc = documents[doc_num - 1]
                    print(f"\n{selected_doc.name}")
                    print("=" * 80)
                    
                    # Ask for line limit
                    lines_input = input("Enter max lines to display (or press Enter for full document): ").strip()
                    max_lines = int(lines_input) if lines_input else None
                    
                    display_document(selected_doc, max_lines)
                else:
                    print(f"Please enter a number between 1 and {len(documents)}")
            except ValueError:
                print("Please enter a valid number, 'list', or 'quit'")
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
