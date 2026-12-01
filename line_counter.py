import os

total_lines = 0

for root, dirs, files in os.walk("./"):
    for file in files:
        if file.endswith("py"):
            with open(root + "/" + file, "r") as fp:
                lines = fp.readlines()
                print(file + " \t has " + str(len(lines)) + " lines")
                total_lines += len(lines)

print(total_lines)

# 18.11.2026 - 1351 loc
# 18.11.2026 - 1712 loc
# 19.11.2026 - 1930 loc