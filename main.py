#!/usr/bin/env python3
import sys
import argparse
from interfaces.cli import analyze_log_cli
from core.parser import LogParser

def main():
    parser = argparse.ArgumentParser(description="מסביר שגיאות פייתון מלוגים")
    parser.add_argument("log_text", nargs="?", help="הדבקת לוג/שגיאה")
    parser.add_argument("-f", "--file", help="קובץ לוג")
    
    args = parser.parse_args()
    
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            log_text = f.read()
    elif args.log_text:
        log_text = args.log_text
    else:
        print("הדבק כאן את הלוג/שגיאה שלך:")
        log_text = sys.stdin.read()
    
    analyze_log_cli(log_text)

if __name__ == "__main__":
    main()
