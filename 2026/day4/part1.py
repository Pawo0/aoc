from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().strip()


cnt = 0
for _, line in enumerate(lines.split("\n")):
    barcode_len = len(line)
    for i in range(1, barcode_len + 1):
        occur = [""] * barcode_len
        flag = True
        for j, digit in enumerate(line):
            place = j % i
            if digit == "?":
                continue
            elif occur[place] == "":
                occur[place] = digit
            elif occur[place] != digit:
                flag = False
                break


        if flag:
            cnt += i
            # print(f"{line} - {i}")
            break
    
print(f"Result: {cnt}")