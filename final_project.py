import os
import re
import sys

# --- Patterns to look for ---
PATTERNS = {
    "Google API Key": re.compile(r"AIza[0-9A-Za-z\-_]{35}"),
    "AWS Access Key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "Slack Token": re.compile(r"xoxb-[0-9]{11}-[0-9]{11}-[0-9a-zA-Z]{24}"),
    "Mailgun Key": re.compile(r"key-[0-9a-zA-Z]{32}"),
    "Private Key": re.compile(r"-----BEGIN (?:RSA|EC|DSA)? PRIVATE KEY-----"),
    "Password": re.compile(r"(?:password|passwd|pwd|secret)\s*[=:]\s*([\"']?[^\"'\s]{6,200}[\"']?)", re.IGNORECASE)
}

# Skip files that probably aren't text
TEXT_EXTENSIONS = {".py", ".js", ".ts", ".java", ".rb", ".go", ".c", ".cpp", ".h", ".sh", ".env", ".txt", ".md", ".json", ".yml", ".yaml", ".ini", ".cfg", ".pem", ".key", ".crt"}

def is_text_file(filename):
    ext = os.path.splitext(filename.lower())[1]
    return ext in TEXT_EXTENSIONS or ext == ""

def scan_file(path):
    results = []
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for lineno, line in enumerate(f, 1):
                for name, regex in PATTERNS.items():
                    match = regex.search(line)
                    if match:
                        results.append((path, lineno, name, match.group(0)))
    except Exception as e:
        print(f"Skipping {path}: {e}")
    return results

def scan_path(path):
    findings = []
    if os.path.isfile(path):
        if is_text_file(path):
            findings.extend(scan_file(path))
    else:
        for root, _, files in os.walk(path):
            for fname in files:
                full_path = os.path.join(root, fname)
                if is_text_file(full_path):
                    findings.extend(scan_file(full_path))
    return findings

def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file_or_dir>")
        return

    path = sys.argv[1]
    if not os.path.exists(path):
        print("Path does not exist:", path)
        return

    print(f"Scanning {path}...\n")
    results = scan_path(path)

    if results:
        for r in results:
            print(f"{r[0]}:{r[1]} [{r[2]}] {r[3]}")
        print(f"\nDone. {len(results)} things found.")
    else:
        print("Done. Nothing found.")

if __name__ == "__main__":
    main()
