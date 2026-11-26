# DES encryption and decryption

## 1. Question

Simulate DES encryption and decryption using Java security libraries.

## 2. Brief explanation

Read a message and password, encrypt with DES-CBC, then decrypt using the same key and IV.

## 3. Extensive explanation

1. Convert the password to UTF-8. `Arrays.copyOf(password, 8)` keeps the first eight bytes and zero-pads shorter passwords, matching the faculty code.
2. `DESKeySpec` and `SecretKeyFactory` create the DES key. DES uses 56 effective key bits and an eight-byte block.
3. `DES/CBC/PKCS5Padding` selects CBC with padding; encryption initialization generates a random eight-byte IV.
4. Print the IV and ciphertext as Base64, then decrypt with the original key and IV. UTF-8 preserves Unicode messages.

The ciphertext changes each run because the IV is random. The first eight password bytes determine the key; longer passwords with identical prefixes give the same key. DES and this direct password conversion are classroom demonstrations, unsuitable for protecting real data. CBC does not authenticate messages.

## 4. How to operate/run the files

Requires Java 11 or later. From this question's folder:

```bash
javac DESCipher.java
java DESCipher
```

Enter the following lines at the prompts:

```text
Hello World
password
```

The output includes `Decrypted: Hello World`. `IV:` and `Encrypted:` contain Base64 values that vary each run.
