"""Faculty examples and security boundaries; generated files stay in temporary folders."""
import contextlib
import importlib.util
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(folder):
    path = next((ROOT / "Part_B").glob(f"{folder}_*/main.py"))
    spec = importlib.util.spec_from_file_location(folder, path)
    module = importlib.util.module_from_spec(spec)
    with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
        original_directory = Path.cwd()
        original = sys.argv
        try:
            os.chdir(folder)
            sys.argv = [str(path)]
            spec.loader.exec_module(module)
        finally:
            sys.argv = original
            os.chdir(original_directory)
    return module


class FacultyPythonTests(unittest.TestCase):
    def test_config_permissions_and_detection_order(self):
        auditor = load("Q1")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "app.conf"
            path.write_text("password=fake\ndebug=true\nssl_enabled=false\n")
            path.chmod(0o666)
            issues = auditor.audit(path)
            self.assertEqual([x[0] for x in issues],
                             ["CRITICAL", "HIGH", "CRITICAL", "MEDIUM", "HIGH"])
            path.write_text("password=\ndebug=false\nssl_enabled=true\n")
            path.chmod(0o600)
            self.assertEqual(auditor.audit(path), [])

    def test_dependency_range_boundaries(self):
        checker = load("Q2")
        for value, expected in [("2.17.9", False), ("2.18", True),
                                ("2.19.1", True), ("2.19.2", False)]:
            vulnerable, safe = checker.check_deps({"requests": value})
            self.assertEqual(bool(vulnerable), expected)
            self.assertEqual(bool(safe), not expected)
        self.assertGreater(checker.version("2.10"), checker.version("2.9"))

    def test_password_strength_salts_and_verification(self):
        manager = load("Q3")
        for _ in range(20):
            password = manager.generate()
            self.assertEqual(len(password), 14)
            self.assertTrue(all(passed for passed, _ in manager.strength(password)))
        self.assertFalse(all(passed for passed, _ in manager.strength("weak")))
        with self.assertRaises(ValueError):
            manager.generate(7)
        self.assertNotEqual(manager.digest(password, "salt1"), manager.digest(password, "salt2"))
        self.assertNotEqual(manager.digest(password, "salt1"), manager.digest("wrong", "salt1"))

    def test_ids_thresholds_and_no_duplicate_brute_alerts(self):
        ids = load("Q4")
        failure = ("192.0.2.1", "LOGIN_FAILED", 0)
        self.assertEqual(ids.analyze_logs([failure] * 3), [])
        self.assertEqual(len(ids.analyze_logs([failure] * 4)), 1)
        self.assertEqual(len(ids.analyze_logs([failure] * 8)), 1)
        transfer = ("192.0.2.2", "LARGE_TRANSFER", 10_000_000)
        self.assertEqual(ids.analyze_logs([transfer]), [])
        transfer = ("192.0.2.2", "LARGE_TRANSFER", 10_000_001)
        self.assertIn("DATA EXFIL", ids.analyze_logs([transfer])[0])
        self.assertIn("PORT SCAN", ids.analyze_logs([("192.0.2.3", "PORT_SCAN", 0)])[0])

    def test_risk_boundaries(self):
        monitor = load("Q6")
        for score, expected in [(0, "LOW"), (9, "LOW"), (10, "MEDIUM"),
                                (19, "MEDIUM"), (20, "HIGH")]:
            self.assertEqual(monitor.risk(score), expected)

    def test_scanner_rules_priority_and_line_numbers(self):
        scanner = load("Q5")
        findings = scanner.scan_code('input("x")\nurl="http://example.invalid"\npickle.loads(data)\nexec(code)')
        self.assertEqual([(x[0], x[1]) for x in findings],
                         [("CRITICAL", 4), ("HIGH", 3), ("MEDIUM", 2), ("LOW", 1)])
        self.assertEqual(scanner.scan_code('print("ordinary line")'), [])

    def test_faculty_sample_reports(self):
        expected = {
            "Q1": ["Found 4 issue(s):", "[MEDIUM] debug enabled"],
            "Q2": ["Scanning 6 packages", "Summary: 3 vulnerable, 3 safe"],
            "Q3": ["Score: 5/5", "correct password: True", "wrong password: False"],
            "Q4": ["Analyzing 10 log entries", "50000000 bytes transferred", "Total alerts: 3"],
            "Q5": ["Found 7 issue(s):", "[CRITICAL]", "[LOW]"],
            "Q6": ["score=21, risk=HIGH", "score=10, risk=MEDIUM", "score=2, risk=LOW"],
        }
        for question, snippets in expected.items():
            path = next((ROOT / "Part_B").glob(f"{question}_*/main.py"))
            with self.subTest(question=question):
                with tempfile.TemporaryDirectory() as folder:
                    output = subprocess.run([sys.executable, str(path)], check=True,
                                            cwd=folder, capture_output=True, text=True).stdout
                for snippet in snippets:
                    self.assertIn(snippet, output)


@unittest.skipUnless(shutil.which("g++"), "g++ is required for C++ checks")
class FacultyCppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.work = Path(cls.temp.name)
        cls.executables = {}
        for source in (ROOT / "Part_A").glob("*/main.cpp"):
            question = source.parent.name.split("_")[0]
            binary = cls.work / question
            subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror",
                            "-pedantic", str(source), "-o", str(binary)], check=True,
                           capture_output=True, text=True)
            cls.executables[question] = binary

    def run_demo(self, question, text=""):
        return subprocess.run([str(self.executables[question])], input=text, text=True,
                              cwd=self.work, capture_output=True, check=True).stdout

    def harness(self, question, body):
        source = next((ROOT / "Part_A").glob(f"{question}_*/main.cpp"))
        path = self.work / f"{question}_test.cpp"
        path.write_text(source.read_text().split("int main()", 1)[0]
                        + "\n#include <cassert>\nint main() {\n" + body + "\n}\n")
        binary = path.with_suffix("")
        subprocess.run(["g++", "-std=c++17", "-fsanitize=undefined",
                        str(path), "-o", str(binary)], capture_output=True, check=True, text=True)
        subprocess.run([str(binary)], cwd=self.work, capture_output=True, check=True, text=True)

    def test_email_and_age_boundaries(self):
        self.harness("Q1", '''
            for (auto text : {"user@example.com", "first.last+tag@sub.example.com"}) assert(email_ok(text));
            for (auto text : {"user..name@example.com", ".user@example.com", "user.@example.com",
                              "user@-example.com", "user@example-.com", "user@localhost"}) assert(!email_ok(text));
            for (auto text : {"1", "120"}) assert(age_ok(text));
            for (auto text : {"0", "121", "-1", "abc", "999999999999"}) assert(!age_ok(text));
        ''')
        self.assertIn("Age valid? YES", self.run_demo("Q1", "user@example.com\n25\n"))

    def test_buffer_capacity_and_clear(self):
        self.harness("Q2", '''
            SafeBuffer b;
            b.store(std::string(63, 'A'));
            assert(b.size() == 63);
            try { b.store(std::string(64, 'B')); assert(false); }
            catch (const std::overflow_error&) {}
            assert(b.size() == 63 && b.get()[0] == 'A');
            b.clear(); assert(b.size() == 0 && b.get()[0] == '\\0');
        ''')

    def test_arithmetic_against_wide_integer_results(self):
        self.harness("Q3", '''
            int values[] = {std::numeric_limits<int>::min(), -46341, -2, -1, 0, 1, 2, 46341,
                            std::numeric_limits<int>::max()};
            for (int a : values) for (int b : values) {
                int (*ops[])(int, int) = {safe_add, safe_subtract, safe_multiply};
                long long expected[] = {(long long)a + b, (long long)a - b, (long long)a * b};
                for (int i = 0; i < 3; ++i) {
                    bool fits = expected[i] >= std::numeric_limits<int>::min()
                             && expected[i] <= std::numeric_limits<int>::max();
                    try { int actual = ops[i](a, b); assert(fits && actual == expected[i]); }
                    catch (const std::overflow_error&) { assert(!fits); }
                }
                bool valid = b && !(a == std::numeric_limits<int>::min() && b == -1);
                try { int actual = safe_divide(a, b); assert(valid && actual == (long long)a / b); }
                catch (const std::exception&) { assert(!valid); }
            }
        ''')
        output = self.run_demo("Q3", "1\n10 20\n4\n1 0\n0\n")
        self.assertIn("Result: 30", output)
        self.assertIn("division by zero", output)

    def test_path_allowlist(self):
        self.harness("Q4", '''
            assert(safe_path("note.txt") == root / "note.txt");
            for (auto name : {"../secret.txt", "/etc/passwd", "~note.txt", "note.py", "", "./note.txt"}) {
                try { safe_path(name); assert(false); }
                catch (const std::invalid_argument&) {}
            }
            fs::create_directory(root);
            fs::path link = root / "cyl56-test-link.txt";
            fs::create_symlink("/etc/passwd", link);
            bool rejected = false;
            try { safe_path(link.filename()); }
            catch (const std::invalid_argument&) { rejected = true; }
            fs::remove(link);
            assert(rejected);
        ''')
        self.assertEqual(self.run_demo("Q4").count("Rejected"), 4)

    def test_array_bounds_and_clear(self):
        self.harness("Q5", '''
            IntegerArray a(3);
            a.at(0) = 10; a.at(1) = 20; a.at(2) = 30;
            assert(a.sum() == 60);
            try { a.at(3); assert(false); } catch (const std::out_of_range&) {}
            a.clear(); a.clear(); assert(a.sum() == 0);
            try { a.at(0); assert(false); } catch (const std::out_of_range&) {}
        ''')
        self.assertIn("Sum: 100", self.run_demo("Q5"))

    def test_logger_format_append_and_blank_rejection(self):
        output = self.run_demo("Q6")
        self.assertEqual(output.count("Rejected: blank message"), 2)
        log = self.work / "app.log"
        lines = log.read_text().splitlines()
        self.assertEqual(len(lines), 3)
        self.assertRegex(lines[0], r"^\d{2}-\d{2}-\d{4} \d{2}:\d{2}:\d{2} \[INFO\]")
        self.run_demo("Q6")
        self.assertEqual(len(log.read_text().splitlines()), 6)


if __name__ == "__main__":
    unittest.main()
