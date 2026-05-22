# Commands

## System

```bash
py main.py system
```

## DNS

```bash
py main.py dns github.com
```

## Ping

```bash
py main.py ping github.com
```

## Ports

```bash
py main.py ports github.com --ports 80,443
```

## HTTP headers

```bash
py main.py headers https://github.com
```

## Web security headers

```bash
py main.py security-headers https://github.com
```

## Password strength

```bash
py main.py password "MyStrongPassword123!"
```

## Hash

```bash
py main.py hash "hello" --algorithm sha256
```

## Log analysis

```bash
py main.py log sample_logs\example.log
```

## IOC extraction

```bash
py main.py ioc sample_logs\example.log
```

## IP info

```bash
py main.py ip-info 8.8.8.8
```

## Subnet calculator

```bash
py main.py subnet 192.168.1.0/24
```

## Reports

```bash
py main.py report system --format json --output reports\system_report
py main.py report log --input sample_logs\example.log --format md --output reports\log_report
py main.py report ioc --input sample_logs\example.log --format json --output reports\ioc_report
```

## AI prompt

```bash
py main.py ai-prompt --input sample_logs\example.log
```
