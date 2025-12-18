
import re
import os
from collections import Counter
from datetime import datetime

LOG_FILE = "keystroke_log.txt"

class LogAnalyzer:
    def __init__(self, log_file=LOG_FILE):
        self.log_file = log_file
        self.content = ""
        self.sessions = []
        
    def load_log(self):
        """Load the log file content."""
        if not os.path.exists(self.log_file):
            print(f"[!] Log file not found: {self.log_file}")
            print("[!] Run keylogger_demo.py first to generate logs.")
            return False
            
        with open(self.log_file, 'r', encoding='utf-8') as f:
            self.content = f.read()
        return True
    
    def extract_typed_text(self):
        """Extract readable text from the log."""
        # Remove timestamps and special key markers for readable text
        text = self.content
        
        # Remove session markers
        text = re.sub(r'=+\n.*?\n=+', '', text)
        
        # Remove timestamps
        text = re.sub(r'\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\]', '', text)
        
        # Process special keys for readability
        text = text.replace(' [SPACE] ', ' ')
        text = text.replace(' [ENTER]\n', '\n')
        text = text.replace(' [TAB] ', '\t')
        text = text.replace(' [BACKSPACE] ', '←')
        
        # Remove other special key markers
        text = re.sub(r'\s*\[.*?\]\s*', '', text)
        
        return text.strip()
    
    def find_potential_passwords(self):
        """
        Demonstrate how keyloggers can capture passwords.
        Looks for patterns that might indicate password entry.
        """
        patterns = []
        
        # Look for text followed by Enter (potential password submission)
        password_pattern = re.findall(r'([^\s\[\]]{4,})\s*\[ENTER\]', self.content)
        
        if password_pattern:
            patterns.append({
                'type': 'Potential Password Entries',
                'items': password_pattern[:5]  # Limit to 5
            })
        
        return patterns
    
    def find_potential_urls(self):
        """Find potential URLs or website names typed."""
        url_patterns = re.findall(r'(?:www\.|https?://|\.com|\.org|\.net)[^\s\[\]]*', 
                                   self.content, re.IGNORECASE)
        return list(set(url_patterns))
    
    def find_potential_emails(self):
        """Find potential email addresses."""
        # Simple email pattern
        email_pattern = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', 
                                   self.content)
        return list(set(email_pattern))
    
    def analyze_typing_patterns(self):
        """Analyze typing patterns and statistics."""
        text = self.extract_typed_text()
        
        # Character frequency
        char_freq = Counter(c.lower() for c in text if c.isalpha())
        
        # Word frequency
        words = re.findall(r'\b\w+\b', text.lower())
        word_freq = Counter(words)
        
        return {
            'total_characters': len(text),
            'total_words': len(words),
            'unique_words': len(set(words)),
            'most_common_chars': char_freq.most_common(10),
            'most_common_words': word_freq.most_common(10)
        }
    
    def count_special_keys(self):
        """Count usage of special keys."""
        special_keys = {
            'BACKSPACE': len(re.findall(r'\[BACKSPACE\]', self.content)),
            'ENTER': len(re.findall(r'\[ENTER\]', self.content)),
            'TAB': len(re.findall(r'\[TAB\]', self.content)),
            'SPACE': len(re.findall(r'\[SPACE\]', self.content)),
            'CTRL': len(re.findall(r'\[CTRL\]', self.content)),
            'ALT': len(re.findall(r'\[ALT\]', self.content)),
        }
        return special_keys
    
    def generate_report(self):
        if not self.load_log():
            return
        
        print("\n" + "=" * 70)
        print("  KEYSTROKE LOG ANALYSIS REPORT")
        print("  Demonstrating Keylogger Security Risks")
        print("=" * 70)
        
        print("\n" + "-" * 70)
        print("📝 EXTRACTED TEXT (What an attacker would see):")
        print("-" * 70)
        extracted = self.extract_typed_text()
        if extracted:
            print(extracted[:500] + "..." if len(extracted) > 500 else extracted)
        else:
            print("[No text captured]")
        
        print("\n" + "-" * 70)
        print("📊 TYPING STATISTICS:")
        print("-" * 70)
        stats = self.analyze_typing_patterns()
        print(f"  Total Characters: {stats['total_characters']}")
        print(f"  Total Words: {stats['total_words']}")
        print(f"  Unique Words: {stats['unique_words']}")
        
        if stats['most_common_words']:
            print("\n  Most Common Words:")
            for word, count in stats['most_common_words'][:5]:
                print(f"    - '{word}': {count} times")
        
        print("\n" + "-" * 70)
        print("⌨️ SPECIAL KEY USAGE:")
        print("-" * 70)
        special = self.count_special_keys()
        for key, count in special.items():
            if count > 0:
                print(f"  {key}: {count} times")
        
        print("\n" + "-" * 70)
        print("⚠️ POTENTIAL SENSITIVE DATA DETECTED:")
        print("-" * 70)
        
        emails = self.find_potential_emails()
        if emails:
            print("\n  📧 Potential Email Addresses:")
            for email in emails[:3]:
                print(f"    - {email}")
        
        urls = self.find_potential_urls()
        if urls:
            print("\n  🌐 Potential URLs/Websites:")
            for url in urls[:3]:
                print(f"    - {url}")
        
        passwords = self.find_potential_passwords()
        if passwords:
            print("\n  🔑 Potential Password Entries:")
            print("    [Entries detected - demonstrates password capture risk]")


if __name__ == "__main__":
    analyzer = LogAnalyzer()
    analyzer.generate_report()
