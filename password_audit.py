import getpass
import string

def main():
    value = getpass.getpass("Enter a password to assess locally (input hidden): ")
    groups = [
        any(c.islower() for c in value),
        any(c.isupper() for c in value),
        any(c.isdigit() for c in value),
        any(c in string.punctuation for c in value),
    ]
    print("Length:", len(value))
    print("Character groups used:", sum(groups), "/ 4")
    if len(value) >= 14 and sum(groups) >= 3:
        print("Basic heuristic: stronger candidate; use a unique password and MFA.")
    else:
        print("Basic heuristic: improve length and uniqueness; consider a password manager.")
    print("Note: this is a simple heuristic, not a breach check or cryptographic strength proof.")

if __name__ == "__main__":
    main()
