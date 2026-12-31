# AE-01 Exercise 2
# attempting to make the secret scanner

from pathlib import Path
import re
# do i use a library that can help do this or do i do this manually
# if manually, all i can think of is regex
bad_var_names = ["token", "key", "secret", "credential", "password"]
def get_all_files():

    all_files = Path("ae-01").rglob("*")
    target_files = []
    for f in all_files:
        if f.suffix in [".py", ".yml", ".yaml"]:
            target_files.append(f)
        

    # scan all .py, .yml, .yaml, excluding .env files
    print("target_files:")
    for file in target_files:
        print(f"\n{file}")

    return target_files
    # then gather variables
    # then use regex to detect if these variable names contain these
    # get the file line containing it

def scan_file(file):

    found_secrets = []

    for i, line in enumerate(file.read_text().splitlines(), start=1):
        # umm idk how to do regex anymore
        # fetch variable names
        # i give up on regex, feel like i wanna just practice it on a seperate session, so im pasting this from ai
        m = re.search(r"(\w+)\s*[=:]\s*\"[^\"]*\"", line)
        if m:
            name = m.group(1)
            if any(kw in name.strip().lower() for kw in bad_var_names):
                print(f"found a secret variable: {name} at line: {i+1}")
                found_secrets.append({"line": i+1, "var": name})

    print(f"in conclusion, all secrets found list: {found_secrets}")

if __name__ == "__main__":
    for file in get_all_files():
        print(f"scanning file: {file}")
        scan_file(file)
    # now how do I go through inside each file

        


