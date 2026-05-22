from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from cyber_toolkit.banner import print_banner
from cyber_toolkit.dns_tools import resolve_dns
from cyber_toolkit.net_tools import check_ports, ping_host
from cyber_toolkit.web_tools import get_http_headers
from cyber_toolkit.security_tools import generate_hash, check_password_strength
from cyber_toolkit.log_analyzer import analyze_log_file
from cyber_toolkit.system_info import get_system_info
from cyber_toolkit.ai_helper import build_ai_analysis_prompt
from cyber_toolkit.ip_tools import analyze_ip, analyze_subnet
from cyber_toolkit.ioc_extractor import extract_iocs_from_file
from cyber_toolkit.security_headers import check_security_headers
from cyber_toolkit.report_generator import save_json_report, save_markdown_report
from cyber_toolkit.utils import print_key_value_table, print_section, print_error, parse_ports


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="Velik Cyber Toolkit",
        description="Defensive Python toolkit for networking, Linux, logs, and security learning.",
    )

    subparsers = parser.add_subparsers(dest="command")

    dns_parser = subparsers.add_parser("dns", help="Resolve domain to IP addresses")
    dns_parser.add_argument("domain", help="Domain name, for example github.com")

    ping_parser = subparsers.add_parser("ping", help="Ping a host")
    ping_parser.add_argument("host", help="Host or IP address")
    ping_parser.add_argument("--count", type=int, default=4, help="Number of ping packets")

    ports_parser = subparsers.add_parser("ports", help="Check selected ports on a host")
    ports_parser.add_argument("host", help="Host or IP address")
    ports_parser.add_argument("--ports", default="22,80,443", help="Comma-separated ports, for example 22,80,443")

    headers_parser = subparsers.add_parser("headers", help="Inspect HTTP response headers")
    headers_parser.add_argument("url", help="URL, for example https://github.com")

    sec_headers_parser = subparsers.add_parser("security-headers", help="Check basic web security headers")
    sec_headers_parser.add_argument("url", help="URL, for example https://github.com")

    hash_parser = subparsers.add_parser("hash", help="Generate hash from text")
    hash_parser.add_argument("text", help="Text to hash")
    hash_parser.add_argument(
        "--algorithm",
        default="sha256",
        choices=["md5", "sha1", "sha256", "sha512"],
        help="Hash algorithm",
    )

    password_parser = subparsers.add_parser("password", help="Check password strength locally")
    password_parser.add_argument("password", help="Password to analyze")

    log_parser = subparsers.add_parser("log", help="Analyze a log file")
    log_parser.add_argument("path", help="Path to log file")

    ioc_parser = subparsers.add_parser("ioc", help="Extract defensive indicators from a text/log file")
    ioc_parser.add_argument("path", help="Path to text/log file")

    ip_parser = subparsers.add_parser("ip-info", help="Analyze an IP address")
    ip_parser.add_argument("ip", help="IPv4 or IPv6 address")

    subnet_parser = subparsers.add_parser("subnet", help="Analyze CIDR subnet")
    subnet_parser.add_argument("cidr", help="Subnet, for example 192.168.1.0/24")

    report_parser = subparsers.add_parser("report", help="Generate simple JSON/Markdown report")
    report_parser.add_argument("type", choices=["system", "log", "ioc"], help="Report type")
    report_parser.add_argument("--input", help="Input file for log/ioc report")
    report_parser.add_argument("--format", choices=["json", "md"], default="json", help="Report format")
    report_parser.add_argument("--output", default="reports/report", help="Output path without extension or with extension")

    subparsers.add_parser("system", help="Show basic system information")

    ai_parser = subparsers.add_parser("ai-prompt", help="Generate AI prompt for technical analysis")
    ai_parser.add_argument("--input", required=True, help="Path to file that should be analyzed")

    return parser


def _save_report(title: str, data: dict[str, object], output: str, report_format: str) -> Path:
    output_path = Path(output)

    if report_format == "json":
        if output_path.suffix != ".json":
            output_path = output_path.with_suffix(".json")
        return save_json_report(data, output_path)

    if output_path.suffix != ".md":
        output_path = output_path.with_suffix(".md")
    return save_markdown_report(title, data, output_path)


def run_command(args: argparse.Namespace) -> int:
    if args.command == "dns":
        result = resolve_dns(args.domain)
        print_section("DNS Lookup")
        print_key_value_table(result)
        return 0

    if args.command == "ping":
        result = ping_host(args.host, args.count)
        print_section("Ping Result")
        print(result)
        return 0

    if args.command == "ports":
        ports = parse_ports(args.ports)
        if len(ports) > 30:
            raise ValueError("For safety, check no more than 30 ports at once.")
        results = check_ports(args.host, ports)
        print_section("Port Check")
        for item in results:
            status = "OPEN" if item["open"] else "CLOSED"
            print(f'{item["host"]}:{item["port"]} -> {status}')
        return 0

    if args.command == "headers":
        result = get_http_headers(args.url)
        print_section("HTTP Headers")
        print_key_value_table(result)
        return 0

    if args.command == "security-headers":
        result = check_security_headers(args.url)
        print_section("Web Security Headers")
        print_key_value_table(result)
        return 0

    if args.command == "hash":
        result = generate_hash(args.text, args.algorithm)
        print_section("Hash Result")
        print_key_value_table(result)
        return 0

    if args.command == "password":
        result = check_password_strength(args.password)
        print_section("Password Strength")
        print_key_value_table(result)
        return 0

    if args.command == "log":
        result = analyze_log_file(Path(args.path))
        print_section("Log Analysis")
        print_key_value_table(result)
        return 0

    if args.command == "ioc":
        result = extract_iocs_from_file(Path(args.path))
        print_section("IOC Extraction")
        print_key_value_table(result)
        return 0

    if args.command == "ip-info":
        result = analyze_ip(args.ip)
        print_section("IP Information")
        print_key_value_table(result)
        return 0

    if args.command == "subnet":
        result = analyze_subnet(args.cidr)
        print_section("Subnet Analysis")
        print_key_value_table(result)
        return 0

    if args.command == "report":
        if args.type == "system":
            data = get_system_info()
            title = "System Information Report"
        elif args.type == "log":
            if not args.input:
                raise ValueError("--input is required for log report")
            data = analyze_log_file(Path(args.input))
            title = "Log Analysis Report"
        elif args.type == "ioc":
            if not args.input:
                raise ValueError("--input is required for ioc report")
            data = extract_iocs_from_file(Path(args.input))
            title = "IOC Extraction Report"
        else:
            raise ValueError("Unknown report type")

        saved_to = _save_report(title, data, args.output, args.format)
        print_section("Report Generated")
        print(f"Saved to: {saved_to}")
        return 0

    if args.command == "system":
        result = get_system_info()
        print_section("System Information")
        print_key_value_table(result)
        return 0

    if args.command == "ai-prompt":
        path = Path(args.input)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")
        content = path.read_text(encoding="utf-8", errors="ignore")
        prompt = build_ai_analysis_prompt(content)
        print_section("AI Analysis Prompt")
        print(prompt)
        return 0

    return 1


def main() -> int:
    print_banner()
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    try:
        return run_command(args)
    except Exception as exc:
        print_error(str(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
