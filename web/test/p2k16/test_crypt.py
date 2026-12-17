def test_crypt():
    password = "woot"
    encoded = "$6$Ytq2bVRLAA8MIiqR$g2IMx.oZ1TK2q6VPzK7b75z10VVxGTjc7v4sPTpkHvngc3NDmYoBQJO9PtSPLa9/EfYz2REV8FZTolNUJLK6u."
    # Use passlib for SHA-512 crypt (deprecated crypt module removed in Python
    # 3.13)
    from passlib.hash import sha512_crypt
    # Verify the password matches the hash
    assert sha512_crypt.verify(password, encoded)
