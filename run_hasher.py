# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from hasher.core import HashTool

def main():
    parser = argparse.ArgumentParser(description="Hash Generator & Verifier CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # String hash command
    str_parser = subparsers.add_parser("string", help="Calculate hash of a text string")
    str_parser.add_argument("text", help="The input text")
    str_parser.add_argument("--algo", "-a", default="sha256", choices=["md5", "sha1", "sha256", "sha512"], help="Hash algorithm")

    # File hash command
    file_parser = subparsers.add_parser("file", help="Calculate hash of a file")
    file_parser.add_argument("filepath", help="Path to the file")
    file_parser.add_argument("--algo", "-a", default="sha256", choices=["md5", "sha1", "sha256", "sha512"], help="Hash algorithm")

    # Verify command
    check_parser = subparsers.add_parser("check", help="Verify a file against a hash")
    check_parser.add_argument("filepath", help="Path to the file")
    check_parser.add_argument("hash", help="The expected hash string")
    check_parser.add_argument("--algo", "-a", default="sha256", help="Hash algorithm used for the hash")

    args = parser.parse_args()

    try:
        if args.command == "string":
            result = HashTool.get_string_hash(args.text, args.algo)
            print(f"{args.algo.upper()}: {result}")
        
        elif args.command == "file":
            result = HashTool.get_file_hash(args.filepath, args.algo)
            print(f"File: {args.filepath}")
            print(f"{args.algo.upper()}: {result}")
            
        elif args.command == "check":
            is_match = HashTool.verify_file(args.filepath, args.hash, args.algo)
            if is_match:
                print("✅ MATCH: The file hash matches the provided hash.")
            else:
                print("❌ MISMATCH: The file hash does NOT match.")
                actual = HashTool.get_file_hash(args.filepath, args.algo)
                print(f"Expected: {args.hash}")
                print(f"Actual:   {actual}")
        
        else:
            parser.print_help()

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
