# AE-01 Exercise 2

from pathlib import Path
import re
import sys

bad_var_names = ["token", "key", "secret", "credential", "password"] # req 3 didnt mention credential but ok

def get_all_files(path):

    all_files = Path(path).rglob("*")
    target_files = []
    for f in all_files:
        if f.suffix in [".py", ".yml", ".yaml"]:
            target_files.append(f)

    return target_files


def scan_file(file):

    found_secrets = []

    for i, line in enumerate(file.read_text().splitlines(), start=1):
        if "# nosecret" in line:
            continue  # deliberate example/allowlisted — not a leak
        m = re.search(r"(\w+)\s*[=:]\s*\"[^\"]*\"", line)
        if m:
            name = m.group(1)
            if any(kw in name.strip().lower() for kw in bad_var_names):
                found_secrets.append({"file": file, "line": i, "var": name})

    return found_secrets  # empty list is fine — it just means "clean"

if __name__ == "__main__":
    # sys.argv = ["check_secrets.py", "lc-01", "ae-01", ...]
    # [1:] skips the script name — the rest are the folders to scan
    target_paths = sys.argv[1:]

    all_findings = []
    for path in target_paths:
        for file in get_all_files(path):
            all_findings.extend(scan_file(file))

    for finding in all_findings:
        print(f"{finding['file']}:{finding['line']} — possible secret in variable '{finding['var']}'")

    if len(all_findings) > 0:
        print(f"\n{len(all_findings)} possible secret(s) found — scan FAILED")
        sys.exit(1)

    print("no secrets found — scan passed")
    sys.exit(0)
