import unittest

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from cyber_toolkit.security_tools import generate_hash, check_password_strength
from cyber_toolkit.utils import parse_ports
from cyber_toolkit.ip_tools import analyze_ip, analyze_subnet
from cyber_toolkit.ioc_extractor import extract_iocs_from_text


class SecurityToolsTests(unittest.TestCase):
    def test_generate_hash_sha256(self):
        result = generate_hash("hello", "sha256")
        self.assertEqual(result["Algorithm"], "sha256")
        self.assertEqual(len(result["Hash"]), 64)

    def test_password_strength_strong(self):
        result = check_password_strength("VeryStrongPassword123!")
        self.assertEqual(result["Rating"], "Strong")

    def test_parse_ports(self):
        self.assertEqual(parse_ports("443,80,22"), [22, 80, 443])

    def test_ip_info(self):
        result = analyze_ip("8.8.8.8")
        self.assertEqual(result["Version"], "IPv4")

    def test_subnet(self):
        result = analyze_subnet("192.168.1.0/24")
        self.assertEqual(result["Prefix length"], "24")

    def test_ioc_extraction(self):
        text = "Failed login from 192.168.1.10 user admin@example.com url=https://example.com"
        result = extract_iocs_from_text(text)
        self.assertIn("192.168.1.10", result["IPv4"])
        self.assertIn("https://example.com", result["URLs"])
        self.assertIn("admin@example.com", result["Emails"])


if __name__ == "__main__":
    unittest.main()
