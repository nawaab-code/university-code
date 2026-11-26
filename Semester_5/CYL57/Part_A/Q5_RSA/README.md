# RSA encryption and decryption

## 1. Question

Generate public/private key pairs, encrypt with the public key, and decrypt with the private key.

## 2. Brief explanation

Generate a 2048-bit RSA key pair, display the key objects, and print the encrypted message in hexadecimal.

## 3. Extensive explanation

1. Read a message as UTF-8 and reject inputs longer than 245 bytes.
2. `KeyPairGenerator` generates a fresh 2048-bit public/private pair. Displaying the private key object follows the faculty example; its `toString()` may show only a provider class and object identifier.
3. `RSA/ECB/PKCS1Padding` explicitly selects the PKCS#1 v1.5 encryption padding used by the standard JDK provider for the faculty's `Cipher.getInstance("RSA")` example. The `ECB` name is a Java naming convention, not a symmetric block mode.
4. Encrypt with the public key and print each ciphertext byte as two uppercase hexadecimal digits.
5. Reinitialize with the private key and decrypt to UTF-8.

A 2048-bit modulus is 256 bytes. PKCS#1 v1.5 padding requires at least 11 bytes, leaving at most 245 message bytes. Ciphertext is 256 bytes, or 512 hexadecimal digits, and varies each run. Unicode characters may consume multiple bytes. For new protocols, prefer RSA-OAEP and hybrid encryption; this exercise reproduces the faculty's padding and output format.

## 4. How to operate/run the files

Requires Java 11 or later. From this question's folder:

```bash
javac RSACipher.java
java RSACipher
```

Enter the following lines at the prompts:

```text
Hello, RSA Encryption!
```

The output includes both key objects, `Encrypted (HEX):` followed by 512 hexadecimal digits, and `Decrypted: Hello, RSA Encryption!`. Keys and ciphertext vary each run.
