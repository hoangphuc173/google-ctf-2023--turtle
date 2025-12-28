# 🐢 Turtle CTF Challenge - Google CTF 2023

> *Are we not all but turtles drifting in the sea, executing instructions as we stumble upon them?*

## 📖 Overview

This repository contains the solution for the **Turtle** challenge from Google CTF 2023 - a reverse engineering challenge involving a custom virtual machine implementation using Python's Turtle graphics library.

## 🎯 Challenge Description

The challenge presents a unique VM where:
- Instructions are executed through turtle graphics movements
- Flag is encoded in a PNG image (`m.png`) as RGB pixel data
- The VM performs a binary search and shuffle operation on the flag
- Goal: Extract the original flag from the static memory image

## 📁 Repository Structure

```
ctf-turtle/
├── README.md           # This file
├── attachment/
│   ├── turt.py        # Original challenge file - Turtle VM implementation
│   └── m.png          # Memory image containing encoded flag
└── solve/
    ├── solve.py       # Automated solution script
    ├── translate.py   # VM instruction translator/decompiler
    ├── trans.txt      # Translated VM instructions
    └── simplify.txt   # Simplified algorithm analysis
```

## 🔍 Solution Approach

### Key Insights

1. **Static Analysis**: The flag is already encoded in `m.png` - no need to execute the VM
2. **Memory Layout**:
   - `M[0:50]` - Flag (50 characters)
   - `M[65:95]` - Permutation array (30 values)
   - `M[95:519]` - Binary search path (424 decisions)

3. **Algorithm**:
   - Inner 30 characters are shuffled using permutation
   - Binary search checks which ASCII characters (43-122) are present
   - Path contains decisions: `1=LEFT`, `2=RIGHT`, `3=FOUND`, `4=NOT_FOUND`

### Solution Steps

1. Extract permutation array from `M[65:95]`
2. Extract binary search path from `M[95:519]`
3. Identify characters marked as `FOUND` (value=3)
4. Reverse the shuffle permutation
5. Reconstruct the original flag: `CTF{...}`

## 🚀 Usage

### Run the Solution

```bash
cd solve
python solve.py
```

### Expected Output

```
============================================================
TURTLE CTF SOLVER
Google CTF 2023 - Reverse Engineering
============================================================

[STEP 1] Loading memory image...
[STEP 2] Extracting permutation array...
[STEP 3] Extracting expected binary search path...
[STEP 4] Analyzing binary search terminals...
[STEP 5] Reversing shuffle permutation...

============================================================
[SUCCESS] FLAG EXTRACTED!
============================================================

  FLAG: CTF{...}
```

## 🛠️ Technical Details

### VM Architecture

The Turtle VM uses:
- **Memory (M)**: Main storage array (RGB pixels)
- **Stack (S)**: Runtime stack for operations
- **Registers (R)**: 9 registers for computation
- **Turtle Graphics**: Visual execution interface

### Encoding Scheme

- Each pixel represents 3 bytes of data (RGB channels)
- Integer values encoded as 24-bit signed integers
- Spatial addressing: `addr = row * width + col`

## 📚 Files Description

### `attachment/turt.py`
Original challenge VM implementation with:
- Turtle graphics instruction executor
- Memory/stack/register operations
- Image loading/drawing functions

### `solve/solve.py`
Automated solver that:
- Parses `m.png` memory image
- Extracts permutation and path data
- Reverses the shuffle algorithm
- Outputs the flag

### `solve/translate.py`
VM instruction translator for analyzing the bytecode structure

## 🏆 Flag Format

```
CTF{30_unique_characters}
```

- Total length: 35 characters
- Inner content: 30 unique ASCII chars (range 43-122)
- Format: Standard CTF flag format

## 📝 License

This solution is provided for educational purposes. Original challenge © 2023 Google LLC (Apache License 2.0).

## 👨‍💻 Author

Security Researcher & CTF Player

---

**Tags**: `reverse-engineering` `ctf` `google-ctf` `python` `turtle-graphics` `vm` `cryptography`
