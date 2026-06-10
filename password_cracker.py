import hashlib


def crack_sha1_hash(hash, use_salts=False):
    # Load passwords
    with open("top-10000-passwords.txt", encoding="utf-8") as f:
        passwords = f.read().splitlines()

    # Load salts
    with open("known-salts.txt", encoding="utf-8") as f:
        salts = f.read().splitlines()

    if not use_salts:
        for password in passwords:
            if hashlib.sha1(password.encode("utf-8")).hexdigest() == hash:
                return password
    else:
        for salt in salts:
            for password in passwords:
                # Try salt prepended: saltpassword
                if hashlib.sha1((salt + password).encode("utf-8")).hexdigest() == hash:
                    return password
                # Try salt appended: passwordsalt
                if hashlib.sha1((password + salt).encode("utf-8")).hexdigest() == hash:
                    return password

    return "PASSWORD NOT IN DATABASE"