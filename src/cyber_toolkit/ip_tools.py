from __future__ import annotations

import ipaddress


def analyze_ip(address: str) -> dict[str, str]:
    """Analyze an IPv4 or IPv6 address in a safe, local way."""
    try:
        ip = ipaddress.ip_address(address.strip())
    except ValueError as exc:
        raise ValueError(f"Invalid IP address: {address}") from exc

    return {
        "IP": str(ip),
        "Version": f"IPv{ip.version}",
        "Private": str(ip.is_private),
        "Global": str(ip.is_global),
        "Loopback": str(ip.is_loopback),
        "Multicast": str(ip.is_multicast),
        "Reserved": str(ip.is_reserved),
        "Link-local": str(ip.is_link_local),
        "Compressed": ip.compressed,
        "Exploded": ip.exploded,
    }


def analyze_subnet(cidr: str) -> dict[str, str]:
    """Analyze a subnet/CIDR range without touching the network."""
    try:
        network = ipaddress.ip_network(cidr.strip(), strict=False)
    except ValueError as exc:
        raise ValueError(f"Invalid subnet/CIDR: {cidr}") from exc

    usable_hosts = network.num_addresses
    if network.version == 4 and network.prefixlen <= 30:
        usable_hosts = max(network.num_addresses - 2, 0)

    first_host = "N/A"
    last_host = "N/A"

    try:
        hosts = list(network.hosts())
        if hosts:
            first_host = str(hosts[0])
            last_host = str(hosts[-1])
    except MemoryError:
        first_host = "Too large to calculate directly"
        last_host = "Too large to calculate directly"

    return {
        "CIDR": str(network),
        "Version": f"IPv{network.version}",
        "Network address": str(network.network_address),
        "Broadcast address": str(network.broadcast_address) if network.version == 4 else "N/A",
        "Netmask": str(network.netmask),
        "Prefix length": str(network.prefixlen),
        "Total addresses": str(network.num_addresses),
        "Usable hosts": str(usable_hosts),
        "First host": first_host,
        "Last host": last_host,
        "Private": str(network.is_private),
        "Global": str(network.is_global),
    }
