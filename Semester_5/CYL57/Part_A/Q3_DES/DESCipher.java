import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Base64;
import java.util.Scanner;
import javax.crypto.Cipher;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.DESKeySpec;
import javax.crypto.SecretKey;
import javax.crypto.spec.IvParameterSpec;

public class DESCipher {
    public static void main(String[] args) throws Exception {
        System.out.print("Message: ");
        Scanner input = new Scanner(System.in);
        String text = input.nextLine();
        System.out.print("Password (first 8 UTF-8 bytes used): ");
        byte[] password = input.nextLine().getBytes(StandardCharsets.UTF_8);
        SecretKey key = SecretKeyFactory.getInstance("DES").generateSecret(
                new DESKeySpec(Arrays.copyOf(password, 8)));
        Cipher cipher = Cipher.getInstance("DES/CBC/PKCS5Padding");
        cipher.init(Cipher.ENCRYPT_MODE, key);
        byte[] iv = cipher.getIV();
        byte[] encrypted = cipher.doFinal(text.getBytes(StandardCharsets.UTF_8));
        System.out.println("IV: " + Base64.getEncoder().encodeToString(iv));
        System.out.println("Encrypted: " + Base64.getEncoder().encodeToString(encrypted));
        cipher.init(Cipher.DECRYPT_MODE, key, new IvParameterSpec(iv));
        System.out.println("Decrypted: " + new String(cipher.doFinal(encrypted), StandardCharsets.UTF_8));
    }
}
