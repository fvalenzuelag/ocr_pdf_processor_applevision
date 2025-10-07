#!/usr/bin/env python3
"""
Search through OCR documents for specific terms
"""

import os
import re
from pathlib import Path

def search_in_documents(search_term, directory="clean_text_output"):
    """Search for a term across all clean text documents"""
    results = []
    
    if not os.path.exists(directory):
        print(f"Directory {directory} not found!")
        return results
    
    # Search through all .txt files
    for file_path in Path(directory).glob("*.txt"):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Case-insensitive search
            if search_term.lower() in content.lower():
                # Find all occurrences with context
                lines = content.split('\n')
                matches = []
                
                for i, line in enumerate(lines):
                    if search_term.lower() in line.lower():
                        # Get context (2 lines before and after)
                        start = max(0, i-2)
                        end = min(len(lines), i+3)
                        context = '\n'.join(lines[start:end])
                        matches.append({
                            'line': i+1,
                            'context': context
                        })
                
                results.append({
                    'file': file_path.name,
                    'matches': matches
                })
        
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
    
    return results

def main():
    """Interactive search tool"""
    print("🔍 OCR Document Search Tool")
    print("=" * 50)
    
    while True:
        search_term = input("\nEnter search term (or 'quit' to exit): ").strip()
        
        if search_term.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not search_term:
            print("Please enter a search term.")
            continue
        
        print(f"\nSearching for: '{search_term}'")
        print("-" * 50)
        
        results = search_in_documents(search_term)
        
        if not results:
            print("No matches found.")
            continue
        
        print(f"Found {len(results)} document(s) with matches:")
        
        for result in results:
            print(f"\n{result['file']}")
            print(f"   {len(result['matches'])} match(es)")
            
            # Show first few matches
            for i, match in enumerate(result['matches'][:3]):
                print(f"\n   Match {i+1} (line {match['line']}):")
                # Clean up context for display
                context_lines = match['context'].split('\n')
                for line in context_lines:
                    if line.strip():
                        print(f"   {line.strip()}")
            
            if len(result['matches']) > 3:
                print(f"   ... and {len(result['matches']) - 3} more matches")

if __name__ == "__main__":
    main()
