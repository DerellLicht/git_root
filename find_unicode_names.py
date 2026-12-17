"""List files whose names contain non-ASCII characters.

Usage: python find_unicode_names.py [folder]     (default: current folder)
"""
import os
import sys


def main():
    """Walk the folder (skipping .git), save the matches as UTF-8 text.

    Writes unicode_names.txt in the current folder, replacing any earlier copy.
    """
    top = sys.argv[1] if len(sys.argv) > 1 else "."
    if not os.path.isdir(top):
        sys.exit("Folder not found: " + top)
    found = []
    for root, dirs, files in os.walk(top):
        if ".git" in dirs:
            dirs.remove(".git")
        for name in files:
            if not name.isascii():
                found.append(os.path.join(root, name))
    with open("unicode_names.txt", "w", encoding="utf-8-sig", errors="replace") as out:
        for path in found:
            out.write(path + "\n")
    print(len(found), "file(s) found; list saved in unicode_names.txt")


if __name__ == "__main__":
    main()
