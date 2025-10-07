#!/usr/bin/env python3
"""
Advanced search and extraction tool for OCR documents
"""

import re
import os
from pathlib import Path
from collections import defaultdict

def search_financial_data(directory="clean_text_output"):
    """Search for financial information across all documents"""
    print("FINANCIAL DATA EXTRACTION")
    print("=" * 50)
    
    financial_data = defaultdict(list)
    
    for file_path in Path(directory).glob("*.txt"):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract financial amounts
            amounts = re.findall(r'US\$[\d,]+(?:\.\d+)?|USD[\d,]+(?:\.\d+)?|MUS\$[\d,]+(?:\.\d+)?', content)
            
            # Extract profit/loss mentions
            profit_loss = re.findall(r'(utilidad|pérdida|ganancia|deficit)\s+[^.]*', content, re.IGNORECASE)
            
            # Extract EBITDA mentions
            ebitda = re.findall(r'Ebitda[^.]*', content, re.IGNORECASE)
            
            if amounts or profit_loss or ebitda:
                financial_data[file_path.name] = {
                    'amounts': amounts,
                    'profit_loss': profit_loss,
                    'ebitda': ebitda
                }
        
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
    
    return financial_data

def search_people_roles(directory="clean_text_output"):
    """Search for people and their roles"""
    print("PEOPLE AND ROLES EXTRACTION")
    print("=" * 50)
    
    people_roles = defaultdict(list)
    
    for file_path in Path(directory).glob("*.txt"):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract people with roles
            role_patterns = [
                r'(Gerente General|Presidente|Secretario|Director)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
                r'don\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
                r'señor\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)'
            ]
            
            roles = []
            for pattern in role_patterns:
                matches = re.findall(pattern, content)
                roles.extend(matches)
            
            if roles:
                people_roles[file_path.name] = roles
        
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
    
    return people_roles

def search_dates_events(directory="clean_text_output"):
    """Search for dates and events"""
    print("📅 DATES AND EVENTS EXTRACTION")
    print("=" * 50)
    
    dates_events = defaultdict(list)
    
    for file_path in Path(directory).glob("*.txt"):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract dates
            date_patterns = [
                r'\b(\d{1,2})\s+de\s+(\w+)\s+de\s+(\d{4})\b',
                r'\b(\d{1,2})\.(\d{1,2})\.(\d{4})\b',
                r'\b(\d{4})\b'
            ]
            
            dates = []
            for pattern in date_patterns:
                matches = re.findall(pattern, content)
                dates.extend(matches)
            
            # Extract session numbers
            sessions = re.findall(r'Sesión\s+N°?(\d+)', content, re.IGNORECASE)
            
            if dates or sessions:
                dates_events[file_path.name] = {
                    'dates': dates,
                    'sessions': sessions
                }
        
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
    
    return dates_events

def generate_financial_summary(financial_data):
    """Generate financial summary"""
    print("\nFINANCIAL SUMMARY")
    print("-" * 30)
    
    all_amounts = []
    all_profit_loss = []
    all_ebitda = []
    
    for file_name, data in financial_data.items():
        all_amounts.extend(data['amounts'])
        all_profit_loss.extend(data['profit_loss'])
        all_ebitda.extend(data['ebitda'])
    
    print(f"Total financial amounts found: {len(all_amounts)}")
    print(f"Profit/Loss mentions: {len(all_profit_loss)}")
    print(f"EBITDA mentions: {len(all_ebitda)}")
    
    # Show unique amounts
    unique_amounts = list(set(all_amounts))
    print(f"\nUnique amounts found:")
    for amount in sorted(unique_amounts)[:20]:  # Show first 20
        print(f"  {amount}")
    
    if len(unique_amounts) > 20:
        print(f"  ... and {len(unique_amounts) - 20} more")

def generate_people_summary(people_roles):
    """Generate people summary"""
    print("\nPEOPLE SUMMARY")
    print("-" * 30)
    
    all_people = []
    for file_name, roles in people_roles.items():
        all_people.extend(roles)
    
    # Count people
    from collections import Counter
    people_count = Counter(all_people)
    
    print(f"Total people mentions: {len(all_people)}")
    print(f"Unique people: {len(people_count)}")
    
    print(f"\nMost mentioned people:")
    for person, count in people_count.most_common(10):
        print(f"  {person}: {count} mentions")

def generate_dates_summary(dates_events):
    """Generate dates summary"""
    print("\n📅 DATES SUMMARY")
    print("-" * 30)
    
    all_dates = []
    all_sessions = []
    
    for file_name, data in dates_events.items():
        all_dates.extend(data['dates'])
        all_sessions.extend(data['sessions'])
    
    print(f"Total dates found: {len(all_dates)}")
    print(f"Total sessions found: {len(all_sessions)}")
    
    if all_sessions:
        print(f"\nSession numbers:")
        for session in sorted(set(all_sessions)):
            print(f"  Session {session}")

def main():
    """Main analysis function"""
    print("🔍 ADVANCED OCR DOCUMENT ANALYSIS")
    print("=" * 60)
    
    directory = "clean_text_output"
    
    # Search for different types of information
    financial_data = search_financial_data(directory)
    people_roles = search_people_roles(directory)
    dates_events = search_dates_events(directory)
    
    # Generate summaries
    generate_financial_summary(financial_data)
    generate_people_summary(people_roles)
    generate_dates_summary(dates_events)
    
    # Save detailed results
    with open("advanced_analysis.txt", 'w', encoding='utf-8') as f:
        f.write("Advanced OCR Document Analysis\n")
        f.write("=" * 60 + "\n\n")
        
        f.write("FINANCIAL DATA:\n")
        f.write("-" * 30 + "\n")
        for file_name, data in financial_data.items():
            f.write(f"\n{file_name}:\n")
            f.write(f"  Amounts: {data['amounts']}\n")
            f.write(f"  Profit/Loss: {data['profit_loss']}\n")
            f.write(f"  EBITDA: {data['ebitda']}\n")
        
        f.write("\n\nPEOPLE AND ROLES:\n")
        f.write("-" * 30 + "\n")
        for file_name, roles in people_roles.items():
            f.write(f"\n{file_name}:\n")
            for role in roles:
                f.write(f"  {role}\n")
        
        f.write("\n\nDATES AND EVENTS:\n")
        f.write("-" * 30 + "\n")
        for file_name, data in dates_events.items():
            f.write(f"\n{file_name}:\n")
            f.write(f"  Dates: {data['dates']}\n")
            f.write(f"  Sessions: {data['sessions']}\n")
    
    print(f"\nDetailed analysis saved to: advanced_analysis.txt")

if __name__ == "__main__":
    main()
