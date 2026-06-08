import re

def main():
    filepath = 'generate_sb3.py'
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # List of replacements for specific number strings to type code 4
    # e.g. [10, "5"] -> [4, "5"]
    replacements = [
        ('[10, "5"]', '[4, "5"]'),
        ('[10, "4"]', '[4, "4"]'),
        ('[10, "3"]', '[4, "3"]'),
        ('[10, "1"]', '[4, "1"]'),
        ('[10, "0"]', '[4, "0"]'),
        ('[10, "-120"]', '[4, "-120"]'),
        ('[10, "-50"]', '[4, "-50"]'),
        ('[10, "90"]', '[4, "90"]'),
        ('[10, "120"]', '[4, "120"]'),
        ('[10, "150"]', '[4, "150"]'),
        ('[10, "2"]', '[4, "2"]'),
        ('[10, "180"]', '[4, "180"]'),
        ('[10, "15"]', '[4, "15"]'),
        ('[10, "20"]', '[4, "20"]'),
        ('[10, "160"]', '[4, "160"]'),
    ]

    for old, new in replacements:
        content = content.replace(old, new)

    # Now let's handle the default empty shadows for math blocks
    # For math inputs (NUM1, NUM2, NUM, STEPS, SIZE, DEGREES, X, Y, VALUE) we want [4, ""] instead of [10, ""]
    # We can match keys like "NUM1": [3, "...", [10, ""]] or "STEPS": [3, "...", [10, ""]]
    pattern = r'(\"(?:NUM1|NUM2|NUM|STEPS|SIZE|DEGREES|X|Y|VALUE|OPERAND1|OPERAND2)\"\s*:\s*\[[13],\s*\"[^\"]+\",\s*\[)10(,\s*\"\")\]\]'
    content = re.sub(pattern, r'\g<1>4\2]]', content)

    # Replace pen_pendown and pen_penup with correct Scratch 3.0 casing
    content = content.replace('"pen_pendown"', '"pen_penDown"')
    content = content.replace('"pen_penup"', '"pen_penUp"')

    # Let's write the modified content back
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully cleaned up generate_sb3.py type codes and pen opcodes!")

if __name__ == '__main__':
    main()
