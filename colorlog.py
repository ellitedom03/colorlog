#!/usr/bin/env python3
"""ColorLog — Colored log output. HamdenTwins Digital. MIT."""
import sys, re, argparse
V="1.0.0"
COLORS = {"ERROR":"\033[91m","WARN":"\033[93m","INFO":"\033[94m","DEBUG":"\033[90m","OK":"\033[92m","RESET":"\033[0m"}
def main():
    p = argparse.ArgumentParser(); p.add_argument("-p","--patterns",default="ERROR,WARN,INFO,DEBUG,OK")
    a = p.parse_args()
    patterns = a.patterns.split(",")
    for line in sys.stdin:
        colored = line.rstrip()
        for pat in patterns:
            p = pat.strip().upper()
            if p in COLORS:
                colored = re.sub(f"({pat})", f"{COLORS[p]}\\1{COLORS['RESET']}", colored, flags=re.I)
        print(colored)
if __name__=="__main__": main()
