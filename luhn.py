#!/usr/bin/env python3
"""Luhn algorithm — credit card number validator and check digit generator."""
import sys
def luhn_check(num):
    digits = [int(d) for d in str(num).replace(" ","").replace("-","")]
    odd = digits[-1::-2]; even = digits[-2::-2]
    return (sum(odd) + sum(d*2 - 9 if d*2 > 9 else d*2 for d in even)) % 10 == 0
def gen_check(num):
    for d in range(10):
        if luhn_check(str(num) + str(d)): return d
    return None
if __name__ == "__main__":
    if len(sys.argv) < 2:
        tests = ["4532015112830366","4532015112830367","79927398713","79927398710"]
        for t in tests: print(f"  {t}: {'✅' if luhn_check(t) else '❌'}")
    elif sys.argv[1] == "--gen":
        num = sys.argv[2]; d = gen_check(num)
        print(f"{num}{d}")
    else:
        print(f"{'✅ Valid' if luhn_check(sys.argv[1]) else '❌ Invalid'}")
