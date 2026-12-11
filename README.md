# Roman Numeral Converter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Convert integers (1–3999) to Roman numerals and Roman numerals back to integers.

## Features
- Integer to Roman numeral conversion (1–3999)
- Roman numeral to integer conversion with validation
- Rejects invalid numerals like `IIII` or `VV`
- One-shot CLI mode and interactive mode, plus `--demo`

## How to Run
```bash
python3 roman_numeral_converter.py --demo
python3 roman_numeral_converter.py 2026
python3 roman_numeral_converter.py MMXXVI
python3 roman_numeral_converter.py
```

## Example output
```
Roman Numeral Converter - demo
  1 = I
  4 = IV
  9 = IX
  58 = LVIII
  1994 = MCMXCIV
  2026 = MMXXVI
  IV = 4
  XIV = 14
  MCMXCIV = 1994
```

## Author
Shabd Vyas
