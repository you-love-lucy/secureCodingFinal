## Secret Scanner CLI

A simple Python command-line tool to scan files and directories for secrets like API keys, passwords, tokens, and private keys.

# Features

Detects common secrets, including:
- Google API Keys
- AWS Access Keys
- Slack Tokens
- Mailgun API Keys
- Private Keys (RSA, EC, DSA)
- Passwords and other secret strings

Recursively scans directories for supported text files

Ignores non-text files based on extension

# Supported File Types

.py, .js, .ts, .java, .rb, .go, .c, .cpp, .h, .sh, .env, .txt, .md, .json, .yml, .yaml, .ini, .cfg, .pem, .key, .crt

# Usage
python secret_scanner.py <file_or_directory>


# Example:

python secret_scanner.py ./my_project


# Output format:

<file_path>:<line_number> [<secret_type>] <secret_value>

# Requirements

Python 3.x

# Notes

Skips files that cannot be read as text

Prints all findings to the console