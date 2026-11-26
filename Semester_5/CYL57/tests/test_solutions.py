"""Run from CYL57: python -m unittest discover -s tests -v.

Requires Java tools. Install requirements.txt to include Scapy packet checks.
Network sends are mocked; no lab traffic or firewall changes are made.
"""
import base64
import importlib.util
import socket
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import MagicMock, call, patch

ROOT = Path(__file__).resolve().parents[1]


def run(command, **kwargs):
    return subprocess.run(command, text=True, capture_output=True, timeout=30, **kwargs)


class JavaSolutions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.classes = {}
        for source in sorted((ROOT / 'Part_A').glob('*/*.java')):
            output = Path(cls.temp.name) / source.stem
            output.mkdir()
            result = run(['javac', '--release', '11', '-d', str(output), str(source)])
            if result.returncode:
                raise AssertionError(result.stderr)
            cls.classes[source.stem] = output

    def execute(self, name, data):
        result = run(['java', '-cp', str(self.classes[name]), name], input=data)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_caesar_known_vector(self):
        output = self.execute('CaesarCipher', 'Attack at dawn!\n3\n')
        self.assertIn('Encrypted: Dwwdfn dw gdzq!', output)
        self.assertIn('Decrypted: Attack at dawn!', output)

    def test_caesar_negative_large_zero_and_extreme_shifts(self):
        for key, expected in [(-1, 'Zab Wxy! 123'), (29, 'Def Abc! 123'),
                              (0, 'Abc Xyz! 123'), (-2147483648, 'Cde Zab! 123')]:
            with self.subTest(key=key):
                output = self.execute('CaesarCipher', f'Abc Xyz! 123\n{key}\n')
                self.assertIn('Encrypted: ' + expected, output)
                self.assertIn('Decrypted: Abc Xyz! 123', output)

    def test_caesar_preserves_non_english(self):
        output = self.execute('CaesarCipher', 'Café नमस्ते\n1\n')
        self.assertIn('Encrypted: Dbgé नमस्ते', output)
        self.assertIn('Decrypted: Café नमस्ते', output)

    def test_playfair_monarchy_vector(self):
        output = self.execute('PlayfairCipher', 'MONARCHY\nINSTRUMENTS\n')
        self.assertIn('Prepared: INSTRUMENTSX', output)
        self.assertIn('Encrypted: GATLMZCLRQXA', output)

    def test_playfair_classic_vector(self):
        output = self.execute('PlayfairCipher', 'PLAYFAIR EXAMPLE\nHIDE THE GOLD IN THE TREE STUMP\n')
        self.assertIn('Encrypted: BMODZBXDNABEKUDMUIXMMOUVIF', output)

    def test_playfair_repeated_letters(self):
        for text, pairs in [('BALLOON', 'BALXLOON'), ('XX', 'XXXX'), ('X', 'XX'),
                            ('Jig!', 'IXIG'), ('123!', '')]:
            with self.subTest(text=text):
                output = self.execute('PlayfairCipher', f'MONARCHY\n{text}\n')
                self.assertIn('Prepared: ' + pairs + '\n', output)

    def test_playfair_default_alphabet(self):
        output = self.execute('PlayfairCipher', '\nAB\n')
        self.assertIn('ABCDE\nFGHIK\nLMNOP\nQRSTU\nVWXYZ', output)
        self.assertIn('Encrypted: BC', output)

    def test_des_and_aes_roundtrips(self):
        for name in ['DESCipher', 'AESCipher']:
            for message in ['', 'Hello crypto', 'नमस्ते café 🔐', 'a' * 257]:
                with self.subTest(name=name, message=message):
                    output = self.execute(name, message + '\npassword\n')
                    self.assertIn('Decrypted: ' + message + '\n', output)
                    encrypted = output.split('Encrypted: ', 1)[1].splitlines()[0]
                    data = base64.b64decode(encrypted, validate=True)
                    iv = base64.b64decode(output.split('IV: ', 1)[1].splitlines()[0], validate=True)
                    if name == 'DESCipher':
                        self.assertEqual(len(iv), 8)
                        self.assertEqual(len(data) % 8, 0)
                    else:
                        self.assertEqual(len(iv), 16)
                        self.assertEqual(len(data), (len(message.encode()) // 16 + 1) * 16)
                        salt = output.split('Salt: ', 1)[1].splitlines()[0]
                        self.assertEqual(len(base64.b64decode(salt, validate=True)), 16)

    def test_crypto_randomness(self):
        for name in ['DESCipher', 'AESCipher', 'RSACipher']:
            with self.subTest(name=name):
                label = 'Encrypted (HEX): ' if name == 'RSACipher' else 'Encrypted: '
                a = self.execute(name, 'same message\npassword\n').split(label)[1].splitlines()[0]
                b = self.execute(name, 'same message\npassword\n').split(label)[1].splitlines()[0]
                self.assertNotEqual(a, b)

    def test_rsa_roundtrip_and_boundary(self):
        for message in ['', 'Hello, RSA Encryption!', 'a' * 245, 'é' * 122]:
            with self.subTest(message=message):
                output = self.execute('RSACipher', message + '\n')
                self.assertIn('Decrypted: ' + message + '\n', output)
                encrypted = output.split('Encrypted (HEX): ', 1)[1].splitlines()[0]
                self.assertEqual(len(encrypted), 512)
                self.assertEqual(len(bytes.fromhex(encrypted)), 256)
                self.assertIn('Public key: ', output)
                self.assertIn('Private key: ', output)

    def test_rsa_rejects_oversized_utf8(self):
        for message in ['a' * 246, 'é' * 123]:
            self.assertIn('Message too long', self.execute('RSACipher', message + '\n'))


class LabFiles(unittest.TestCase):
    def test_every_question_has_a_readme(self):
        for part in ('Part_A', 'Part_B'):
            folders = sorted((ROOT / part).glob('Q*'))
            self.assertEqual(len(folders), 5)
            for folder in folders:
                with self.subTest(folder=folder.name):
                    text = (folder / 'README.md').read_text()
                    self.assertIn('## 1. Question', text)
                    self.assertIn('## 2. Brief explanation', text)
                    if part == 'Part_A':
                        self.assertIn('## 3. Extensive explanation', text)
                        self.assertIn('## 4. How to operate/run the files', text)
                        self.assertTrue(any(folder.glob('*.java')))
                    else:
                        self.assertIn('## 4. Procedure', text)

def load_script(relative):
    path = ROOT / relative
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class NetworkScripts(unittest.TestCase):
    @unittest.skipUnless(importlib.util.find_spec('scapy'), 'Install requirements.txt for Scapy checks')
    def test_probe_fields_without_sending(self):
        from scapy.all import ICMP, IP, TCP, UDP, Raw
        module = load_script('Part_B/Q2_Packet_Crafting/packet_lab.py')
        with patch.object(module, 'send') as send, patch.object(module.time, 'sleep'):
            module.main('192.168.56.20')
        packets = [args.args[0] for args in send.call_args_list]
        self.assertEqual(len(packets), 7)
        self.assertTrue(all(p[IP].dst == '192.168.56.20' for p in packets))
        self.assertEqual(packets[0][ICMP].type, 8)
        self.assertEqual([(p[TCP].dport, str(p[TCP].flags)) for p in packets if TCP in p],
                         [(80, 'S'), (22, 'S'), (22, ''), (22, 'F'), (80, 'PA')])
        self.assertEqual(packets[5][UDP].dport, 53)
        self.assertEqual(packets[5][Raw].load, b'TestUDP')
        self.assertEqual(packets[6][Raw].load, b'HelloFromScapy')

    def test_five_broadcast_messages_and_socket_cleanup(self):
        module = load_script('Part_B/Q5_UDP_Broadcast/broadcast_sender.py')
        sock = MagicMock()
        with patch.object(module.socket, 'socket') as factory, patch.object(module.time, 'sleep'):
            factory.return_value.__enter__.return_value = sock
            module.main()
        factory.assert_called_once_with(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt.assert_called_once_with(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        self.assertEqual(sock.sendto.call_args_list, [
            call(f'DEVICE_DISCOVERY_{i}'.encode(), ('255.255.255.255', 4000))
            for i in range(5)
        ])
        factory.return_value.__exit__.assert_called_once()

    def test_listener_prints_each_message_and_handles_ctrl_c(self):
        module = load_script('Part_B/Q5_UDP_Broadcast/broadcast_listener.py')
        sock = MagicMock()
        sock.recvfrom.side_effect = [
            (b'DEVICE_DISCOVERY_0', ('192.168.56.10', 54321)),
            (b'DEVICE_DISCOVERY_1', ('192.168.56.10', 54321)),
            KeyboardInterrupt,
        ]
        with patch.object(module.socket, 'socket') as factory, patch('builtins.print') as output:
            factory.return_value.__enter__.return_value = sock
            module.main()
        sock.bind.assert_called_once_with(('', 4000))
        output.assert_any_call("Broadcast from ('192.168.56.10', 54321): DEVICE_DISCOVERY_0")
        output.assert_any_call("Broadcast from ('192.168.56.10', 54321): DEVICE_DISCOVERY_1")
        output.assert_any_call('Listener stopped manually.')
        factory.return_value.__exit__.assert_called_once()


if __name__ == '__main__':
    unittest.main()
