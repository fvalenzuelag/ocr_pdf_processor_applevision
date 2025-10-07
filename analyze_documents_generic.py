#!/usr/bin/env python3
"""
Generic document analysis for OCR results
Works with any type of PDF documents from any source
"""

import os
import re
from collections import Counter
from pathlib import Path

def analyze_documents(input_dir, output_report_path):
    """Analyze documents and generate comprehensive report"""
    print("OCR Documents Analysis Report")
    print("============================================================")
    
    if not os.path.exists(input_dir):
        print(f"ERROR: Directory {input_dir} not found")
        return
    
    files = [f for f in os.listdir(input_dir) if f.endswith('_clean.txt')]
    print(f"Processing {len(files)} documents...")

    all_words = []
    document_details = []
    all_people_mentions = []
    all_amount_mentions = []
    document_topics = Counter()

    # Generic keywords for topic extraction
    topic_keywords = {
        'Financial': ['financial', 'financiero', 'budget', 'presupuesto', 'revenue', 'ingreso', 'profit', 'utilidad', 'loss', 'pérdida', 'cost', 'costo', 'ebitda', 'usd', 'dollar', 'dólar'],
        'Legal': ['legal', 'legal', 'contract', 'contrato', 'agreement', 'acuerdo', 'terms', 'términos', 'clause', 'cláusula', 'law', 'ley'],
        'Technical': ['technical', 'técnico', 'specification', 'especificación', 'system', 'sistema', 'process', 'proceso', 'method', 'método'],
        'Administrative': ['administrative', 'administrativo', 'management', 'gestión', 'director', 'director', 'board', 'junta', 'meeting', 'reunión'],
        'Medical': ['medical', 'médico', 'health', 'salud', 'patient', 'paciente', 'treatment', 'tratamiento', 'diagnosis', 'diagnóstico'],
        'Educational': ['educational', 'educativo', 'student', 'estudiante', 'course', 'curso', 'training', 'entrenamiento', 'learning', 'aprendizaje']
    }

    # Generic patterns for people names
    person_patterns = [
        r'(?:Mr\.|Mrs\.|Ms\.|Dr\.|Prof\.|señor|señora|don|doña)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
        r'([A-Z][a-z]+\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
        r'(?:President|Director|Manager|CEO|CFO|Secretary)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)'
    ]
    
    # Generic patterns for amounts and numbers
    amount_patterns = [
        r'(?:US\$|USD|\$)\s*[\d,]+(?:\.\d+)?',  # Currency amounts
        r'[\d,]+(?:\.\d+)?\s*(?:million|millions|millón|millones|billion|billions|billón|billones)',  # Large numbers
        r'\b\d{1,3}(?:,\d{3})*(?:\.\d+)?\b'  # General numbers
    ]

    for filename in files:
        filepath = os.path.join(input_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            words = content.split()
            all_words.extend(words)

            doc_words_count = len(words)
            
            # Extract topics for the document
            doc_topics = set()
            for topic, keywords in topic_keywords.items():
                if any(re.search(r'\b' + re.escape(kw) + r'\b', content, re.IGNORECASE) for kw in keywords):
                    doc_topics.add(topic)
                    document_topics[topic] += 1

            # Extract people mentions
            people_mentions = []
            for pattern in person_patterns:
                people_mentions.extend(re.findall(pattern, content))
            all_people_mentions.extend(people_mentions)

            # Extract amount mentions
            amount_mentions = []
            for pattern in amount_patterns:
                amount_mentions.extend(re.findall(pattern, content))
            all_amount_mentions.extend(amount_mentions)

            document_details.append({
                'filename': filename,
                'words': doc_words_count,
                'topics': sorted(list(doc_topics)),
                'people_mentions_count': len(people_mentions),
                'amount_mentions_count': len(amount_mentions)
            })

    # Overall Statistics
    total_words = len(all_words)
    avg_words_per_doc = total_words / len(document_details) if document_details else 0

    # Most mentioned people
    people_counter = Counter(all_people_mentions)
    most_common_people = people_counter.most_common(10)

    # Most mentioned amounts
    amount_counter = Counter(all_amount_mentions)
    most_common_amounts = amount_counter.most_common(10)

    with open(output_report_path, 'w', encoding='utf-8') as f_out:
        f_out.write("OCR Documents Analysis Report\n")
        f_out.write("============================================================\n")
        f_out.write(f"Processing {len(document_details)} documents...\n\n")

        f_out.write("SUMMARY STATISTICS\n")
        f_out.write("------------------------------\n")
        f_out.write(f"Total documents: {len(document_details)}\n")
        f_out.write(f"Total words: {total_words}\n")
        f_out.write(f"Average words per document: {avg_words_per_doc:.0f}\n\n")

        f_out.write("MOST MENTIONED PEOPLE\n")
        f_out.write("------------------------------\n")
        for person, count in most_common_people:
            f_out.write(f"{person}: {count} mentions\n")
        f_out.write("\n")

        f_out.write("MENTIONED AMOUNTS\n")
        f_out.write("------------------------------\n")
        for amount, count in most_common_amounts:
            f_out.write(f"{amount}: {count} mentions\n")
        f_out.write("\n")

        f_out.write("DOCUMENT TOPICS\n")
        f_out.write("------------------------------\n")
        for topic, count in document_topics.most_common():
            f_out.write(f"{topic}: {count} documents\n")
        f_out.write("\n")

        f_out.write("DOCUMENT DETAILS\n")
        f_out.write("------------------------------\n")
        for doc in document_details:
            f_out.write(f"{doc['filename']}\n")
            f_out.write(f"  Words: {doc['words']}\n")
            f_out.write(f"  Topics: {', '.join(doc['topics'])}\n")
            f_out.write(f"  People: {doc['people_mentions_count']}\n")
            f_out.write(f"  Amounts: {doc['amount_mentions_count']}\n\n")
        
        f_out.write(f"Detailed report saved to: {output_report_path}\n")

    print(f"Detailed report saved to: {output_report_path}")

def main():
    """Main function with command line argument support"""
    import sys
    
    if len(sys.argv) > 1:
        input_directory = sys.argv[1]
    else:
        input_directory = 'clean_text_output'  # Default directory
    
    if len(sys.argv) > 2:
        output_report_filepath = sys.argv[2]
    else:
        output_report_filepath = 'analysis_report.txt'  # Default output
    
    analyze_documents(input_directory, output_report_filepath)

if __name__ == "__main__":
    main()
