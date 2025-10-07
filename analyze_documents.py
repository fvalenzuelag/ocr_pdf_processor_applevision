#!/usr/bin/env python3
"""
Comprehensive analysis of OCR documents
"""

import os
import re
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime

def extract_dates(text):
    """Extract dates from text"""
    date_patterns = [
        r'\b(\d{1,2})\s+de\s+(\w+)\s+de\s+(\d{4})\b',  # 22 de diciembre de 2016
        r'\b(\d{1,2})\.(\d{1,2})\.(\d{4})\b',  # 22.12.2016
        r'\b(\d{1,2})/(\d{1,2})/(\d{4})\b',  # 22/12/2016
        r'\b(\d{4})\b'  # 2016, 2017
    ]
    
    dates = []
    for pattern in date_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        dates.extend(matches)
    
    return dates

def extract_amounts(text):
    """Extract monetary amounts from text"""
    amount_patterns = [
        r'US\$[\d,]+(?:\.\d+)?',  # US$47, US$11.5
        r'USD[\d,]+(?:\.\d+)?',   # USD372MM
        r'MUS\$[\d,]+(?:\.\d+)?', # MUS$11,1
        r'\$[\d,]+(?:\.\d+)?',    # $47
        r'[\d,]+(?:\.\d+)?\s*(?:millones|millón)',  # 47 millones
    ]
    
    amounts = []
    for pattern in amount_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        amounts.extend(matches)
    
    return amounts

def extract_people(text):
    """Extract people names from text"""
    # Common patterns for names in Spanish
    name_patterns = [
        r'don\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',  # don Roberto de Andraca
        r'señor\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',  # señor Fernando
        r'([A-Z][a-z]+\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',  # Roberto de Andraca
    ]
    
    people = []
    for pattern in name_patterns:
        matches = re.findall(pattern, text)
        people.extend(matches)
    
    return people

def analyze_document(file_path):
    """Analyze a single document"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Basic stats
        word_count = len(content.split())
        char_count = len(content)
        line_count = len(content.split('\n'))
        
        # Extract entities
        dates = extract_dates(content)
        amounts = extract_amounts(content)
        people = extract_people(content)
        
        # Extract key topics
        topics = []
        if 'utilidad' in content.lower():
            topics.append('Utilidades')
        if 'directorio' in content.lower():
            topics.append('Directorio')
        if 'presupuesto' in content.lower():
            topics.append('Presupuesto')
        if 'acta' in content.lower():
            topics.append('Acta')
        if 'sesión' in content.lower():
            topics.append('Sesión')
        
        return {
            'file': file_path.name,
            'word_count': word_count,
            'char_count': char_count,
            'line_count': line_count,
            'dates': dates,
            'amounts': amounts,
            'people': people,
            'topics': topics
        }
    
    except Exception as e:
        print(f"Error analyzing {file_path}: {e}")
        return None

def generate_summary_report(directory="clean_text_output"):
    """Generate a comprehensive summary report"""
    print("OCR Documents Analysis Report")
    print("=" * 60)
    
    # Get all documents
    documents = list(Path(directory).glob("*.txt"))
    
    if not documents:
        print(f"No documents found in {directory}")
        return
    
    print(f"Processing {len(documents)} documents...")
    
    # Analyze all documents
    analyses = []
    all_people = Counter()
    all_amounts = Counter()
    all_dates = Counter()
    all_topics = Counter()
    total_words = 0
    
    for doc in documents:
        analysis = analyze_document(doc)
        if analysis:
            analyses.append(analysis)
            all_people.update(analysis['people'])
            all_amounts.update(analysis['amounts'])
            all_dates.update(analysis['dates'])
            all_topics.update(analysis['topics'])
            total_words += analysis['word_count']
    
    # Generate report
    print(f"\nSUMMARY STATISTICS")
    print("-" * 30)
    print(f"Total documents: {len(analyses)}")
    print(f"Total words: {total_words:,}")
    print(f"Average words per document: {total_words // len(analyses):,}")
    
    # Most mentioned people
    print(f"\nMOST MENTIONED PEOPLE")
    print("-" * 30)
    for person, count in all_people.most_common(10):
        print(f"{person}: {count} mentions")
    
    # Most mentioned amounts
    print(f"\nMENTIONED AMOUNTS")
    print("-" * 30)
    for amount, count in all_amounts.most_common(10):
        print(f"{amount}: {count} mentions")
    
    # Document topics
    print(f"\nDOCUMENT TOPICS")
    print("-" * 30)
    for topic, count in all_topics.most_common():
        print(f"{topic}: {count} documents")
    
    # Document details
    print(f"\nDOCUMENT DETAILS")
    print("-" * 30)
    for analysis in sorted(analyses, key=lambda x: x['word_count'], reverse=True):
        print(f"{analysis['file']}")
        print(f"  Words: {analysis['word_count']:,}")
        print(f"  Topics: {', '.join(analysis['topics'])}")
        print(f"  People: {len(analysis['people'])}")
        print(f"  Amounts: {len(analysis['amounts'])}")
        print()
    
    # Save detailed report
    report_file = "analysis_report.txt"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("OCR Documents Analysis Report\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total documents: {len(analyses)}\n")
        f.write(f"Total words: {total_words:,}\n\n")
        
        f.write("DOCUMENT DETAILS:\n")
        f.write("-" * 30 + "\n")
        for analysis in analyses:
            f.write(f"\n{analysis['file']}\n")
            f.write(f"  Words: {analysis['word_count']:,}\n")
            f.write(f"  Characters: {analysis['char_count']:,}\n")
            f.write(f"  Lines: {analysis['line_count']}\n")
            f.write(f"  Topics: {', '.join(analysis['topics'])}\n")
            f.write(f"  People mentioned: {len(analysis['people'])}\n")
            f.write(f"  Amounts mentioned: {len(analysis['amounts'])}\n")
    
    print(f"Detailed report saved to: {report_file}")

def main():
    """Main analysis function"""
    generate_summary_report()

if __name__ == "__main__":
    main()
