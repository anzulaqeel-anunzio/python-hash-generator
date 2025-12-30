# Hash Generator & Verifier

A straightforward command-line utility to generate cryptography hashes (MD5, SHA1, SHA256, SHA512) for strings and files. It also includes a verification mode to check file integrity against a known hash.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Multi-Algorithm**: Supports MD5, SHA1, SHA256 (default), and SHA512.
*   **File Hashing**: Efficiently hashes files of any size using chunked reading.
*   **Integrity Check**: Quickly verify if a downloaded file matches its checksum.

## Usage

```bash
python run_hasher.py [command] [options]
```

### Commands

*   `string`: Hash a text string.
*   `file`: Hash a file.
*   `check`: Verify a file against a hash.

### Examples

**1. Hash a String**
```bash
python run_hasher.py string "hello world" --algo md5
# Output: MD5: 5eb63bbbe01eeed093cb22bb8f5acdc3
```

**2. Hash a File**
```bash
python run_hasher.py file ./my-app.zip -a sha256
```

**3. Verify a File**
Check if your ISO is corrupted:
```bash
python run_hasher.py check ./ubuntu.iso 5a4b3c... --algo sha256
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
