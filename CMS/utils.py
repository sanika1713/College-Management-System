import msvcrt
import sys
import hashlib

def encryptPassword(password):
    return hashlib.sha256(password.encode()).hexdigest()

# print(encryptPassword('xyz123'))


def masked_input(prompt="Enter password: "):
    print(prompt, end="", flush=True)
    pwd = ""
    while True:
        ch = msvcrt.getch()
        if ch in {b"\r", b"\n"}:  
            print()
            break
        elif ch == b"\x08":        

            if pwd:
                pwd = pwd[:-1]
                sys.stdout.write("\b \b")
                sys.stdout.flush()
        else:
            pwd += ch.decode()
            sys.stdout.write("*")
            sys.stdout.flush()
    return pwd