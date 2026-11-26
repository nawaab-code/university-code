import java.nio.charset.StandardCharsets;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.util.Scanner;
import javax.crypto.Cipher;

public class RSACipher {
    public static void main(String[] args) throws Exception {
        System.out.print("Message (at most 245 UTF-8 bytes): ");
        byte[] text = new Scanner(System.in).nextLine().getBytes(StandardCharsets.UTF_8);
        if (text.length > 245) {
            System.out.println("Message too long: use at most 245 UTF-8 bytes.");
            return;
        }
        KeyPairGenerator generator = KeyPairGenerator.getInstance("RSA");
        generator.initialize(2048);
        KeyPair keys = generator.generateKeyPair();
        Cipher cipher = Cipher.getInstance("RSA/ECB/PKCS1Padding");
        cipher.init(Cipher.ENCRYPT_MODE, keys.getPublic());
        byte[] encrypted = cipher.doFinal(text);
        System.out.println("Public key: " + keys.getPublic());
        System.out.println("Private key: " + keys.getPrivate());
        System.out.print("Encrypted (HEX): ");
        for (byte value : encrypted) System.out.printf("%02X", value & 0xff);
        System.out.println();
        cipher.init(Cipher.DECRYPT_MODE, keys.getPrivate());
        System.out.println("Decrypted: " + new String(cipher.doFinal(encrypted), StandardCharsets.UTF_8));
    }
}
