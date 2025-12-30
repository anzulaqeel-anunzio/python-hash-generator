# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import hashlib
import os

class HashTool:
    ALGORITHMS = {
        'md5': hashlib.md5,
        'sha1': hashlib.sha1,
        'sha256': hashlib.sha256,
        'sha512': hashlib.sha512
    }

    @staticmethod
    def get_string_hash(text, algo='sha256'):
        algo = algo.lower()
        if algo not in HashTool.ALGORITHMS:
            raise ValueError(f"Algorithm '{algo}' not supported.")
        
        hasher = HashTool.ALGORITHMS[algo]()
        hasher.update(text.encode('utf-8'))
        return hasher.hexdigest()

    @staticmethod
    def get_file_hash(filepath, algo='sha256'):
        algo = algo.lower()
        if algo not in HashTool.ALGORITHMS:
            raise ValueError(f"Algorithm '{algo}' not supported.")
        
        hasher = HashTool.ALGORITHMS[algo]()
        try:
            with open(filepath, 'rb') as f:
                # Read in chunks to handle large files
                for chunk in iter(lambda: f.read(4096), b""):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except FileNotFoundError:
            raise FileNotFoundError(f"File '{filepath}' not found.")

    @staticmethod
    def verify_file(filepath, expected_hash, algo='sha256'):
        actual_hash = HashTool.get_file_hash(filepath, algo)
        return actual_hash.lower() == expected_hash.lower()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
