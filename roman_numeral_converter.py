"""Roman Numeral Converter - convert integers (1-3999) to Roman numerals and back.
Usage:
    python3 roman_numeral_converter.py --demo
    python3 roman_numeral_converter.py 2026
    python3 roman_numeral_converter.py MMXXVI
    python3 roman_numeral_converter.py          # interactive mode
"""
import re, sys

TABLE = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
         (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
VALUES = {sym: val for val, sym in TABLE}
ROMAN_RE = re.compile(r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$")

def int_to_roman(number):
    if not isinstance(number, int) or not 1 <= number <= 3999:
        raise ValueError("Number must be an integer between 1 and 3999")
    result = []
    for value, symbol in TABLE:
        while number >= value:
            result.append(symbol)
            number -= value
    return "".join(result)

def roman_to_int(roman):
    roman = roman.strip().upper()
    if not ROMAN_RE.match(roman):
        raise ValueError(f"Invalid Roman numeral: {roman}")
    total, prev = 0, 0
    for ch in reversed(roman):
        val = VALUES[ch]
        total += val if val >= prev else -val
        prev = max(prev, val)
    return total

def demo():
    print("Roman Numeral Converter - demo")
    for n in (1, 4, 9, 58, 1994, 2026):
        print(f"  {n} = {int_to_roman(n)}")
    for r in ("IV", "XIV", "MCMXCIV"):
        print(f"  {r} = {roman_to_int(r)}")

def interactive():
    print("Roman Numeral Converter (1-3999). Type 'q' to quit.")
    while True:
        try:
            raw = input("\nEnter a number (e.g. 2026) or a Roman numeral (e.g. MMXXVI): ").strip()
            if raw.lower() in ("q", "quit", "exit"):
                break
            if raw.isdigit():
                print(f"{raw} = {int_to_roman(int(raw))}")
            else:
                print(f"{raw.upper()} = {roman_to_int(raw)}")
        except Exception as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            break

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--demo" in argv:
        demo(); return 0
    if len(argv) == 1:
        arg = argv[0]
        if arg in ("-h", "--help"):
            print(__doc__); return 0
        try:
            print(int_to_roman(int(arg)) if arg.isdigit() else roman_to_int(arg)); return 0
        except Exception as e:
            print(f"Error: {e}"); return 1
    interactive(); return 0

if __name__ == "__main__":
    raise SystemExit(main())
