import re

pattern = re.compile(r"^(1*(01*0))*1*$")

tests = ["", "11", "00", "1010", "110011", "010", "1001"]

for s in tests:
    print(f"{s!r} -> {bool(pattern.fullmatch(s))}")
