print("A B | AND | OR | XOR | IMP")
for a in:
    for b in:
        imp = int((not a) or b)
        print(f"{a} {b} |  {a and b}  | {a or b}  | {a ^ b}  |  {imp}")
