#!/usr/bin/python3
#coding: utf-8

import re
import shutil
import subprocess
import sys

# python3 wichSystem.py 10.10.10.188 

if len(sys.argv) != 2:
    print("\n[!] Uso: python3 " + sys.argv[0] + " <direccion-ip>\n")
    sys.exit(1)

def get_ttl(ip_address):

    ping = shutil.which("ping")
    if ping is None:
        raise RuntimeError("The ping command is not installed")

    result = subprocess.run(
        [ping, "-c", "1", "-W", "2", ip_address],
        capture_output=True,
        text=True,
        check=False,
    )
    match = re.search(r"ttl[=](\d{1,3})", result.stdout, re.IGNORECASE)
    if match is None:
        raise RuntimeError(f"Unable to determine TTL for {ip_address}")
    return match.group(1)

def get_os(ttl):

    ttl = int(ttl)

    if ttl <= 64:
        return "Linux"
    elif ttl <= 128:
        return "Windows"
    else:
        return "Not Found"

if __name__ == '__main__':

    ip_address = sys.argv[1]

    ttl = get_ttl(ip_address)

    os_name = get_os(ttl)
    print("\n\t%s (ttl -> %s): %s" % (ip_address, ttl, os_name))
