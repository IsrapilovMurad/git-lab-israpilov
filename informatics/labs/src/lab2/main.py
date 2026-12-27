def print_truth_table():
    print("A | B | AND | OR | XOR | A -> B")
    print("-" * 31)
    for a in range(2):
        for b in range(2):
            imp = int((not a) or b)
            print(f"{a} | {b} |  {a and b}  | {a or b}  |  {a ^ b}  |   {imp}")

if __name__ == "__main__":
    print_truth_table()
