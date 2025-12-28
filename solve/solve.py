#!/usr/bin/env python3
"""
TURTLE CTF SOLVER
Google CTF 2023 - Turtle Challenge

Khai thác lỗ hổng static data trong m.png để extract flag
mà không cần thực thi VM.

Author: Security Analyst
"""

from PIL import Image
import os

def solve(m_png_path="../attachment/m.png"):
    """
    Solve the Turtle challenge by analyzing m.png
    
    The key insight is that m.png contains:
    - M[65:95]: Permutation array (30 values)
    - M[95:519]: Expected binary search path
    
    By analyzing the path, we can determine which characters
    are in the flag (those with FOUND=3 terminal value)
    """
    
    print("=" * 60)
    print("TURTLE CTF SOLVER")
    print("Google CTF 2023 - Reverse Engineering")
    print("=" * 60)
    
    # Check if file exists
    if not os.path.exists(m_png_path):
        print(f"Error: {m_png_path} not found")
        return None
    
    # ═══════════════════════════════════════════════════════════
    # STEP 1: Load memory image
    # ═══════════════════════════════════════════════════════════
    print("\n[STEP 1] Loading memory image...")
    
    im = Image.open(m_png_path).convert("RGB")
    w, h = im.size
    px = im.load()
    
    # Flatten to 1D array (row-major: addr = row * width + col)
    M = [px[col, row] for row in range(h) for col in range(w)]
    
    print(f"  Image size: {w} x {h} pixels")
    print(f"  Total memory slots: {len(M)}")
    
    # ═══════════════════════════════════════════════════════════
    # STEP 2: Extract permutation array (M[65:95])
    # ═══════════════════════════════════════════════════════════
    print("\n[STEP 2] Extracting permutation array from M[65:95]...")
    
    # Permutation values are stored in Red channel
    perm = [M[i][0] for i in range(65, 95)]
    
    print(f"  Permutation (30 values): {perm}")
    
    # ═══════════════════════════════════════════════════════════
    # STEP 3: Extract expected path (M[95:519])
    # ═══════════════════════════════════════════════════════════
    print("\n[STEP 3] Extracting expected binary search path...")
    
    path = [M[i][0] for i in range(95, 95 + 424)]
    
    # Count value occurrences
    counts = {}
    for v in path:
        counts[v] = counts.get(v, 0) + 1
    
    print(f"  Path length: {len(path)} decisions")
    print(f"  Value distribution:")
    print(f"    1 (GO_LEFT):   {counts.get(1, 0)}")
    print(f"    2 (GO_RIGHT):  {counts.get(2, 0)}")
    print(f"    3 (FOUND):     {counts.get(3, 0)}")
    print(f"    4 (NOT_FOUND): {counts.get(4, 0)}")
    
    # ═══════════════════════════════════════════════════════════
    # STEP 4: Analyze path to find characters in flag
    # ═══════════════════════════════════════════════════════════
    print("\n[STEP 4] Analyzing binary search terminals...")
    
    # For each character 43-122, the binary search ends with either:
    # - 3 (FOUND): character IS in the flag
    # - 4 (NOT_FOUND): character is NOT in the flag
    
    # Filter for terminal values only
    terminals = [v for v in path if v in [3, 4]]
    
    print(f"  Possible characters: 80 (ASCII 43-122)")
    print(f"  Terminal decisions: {len(terminals)}")
    
    # Map characters to found/not-found
    chars = list(range(43, 123))  # '+' to 'z'
    
    if len(terminals) != len(chars):
        print(f"  Warning: terminals ({len(terminals)}) != chars ({len(chars)})")
    
    # Character is in flag if terminal value is 3 (FOUND)
    flag_chars = []
    for i, c in enumerate(chars):
        if i < len(terminals) and terminals[i] == 3:
            flag_chars.append(chr(c))
    
    # These are the sorted characters that appear in the flag
    sorted_flag = ''.join(flag_chars)
    
    print(f"  Characters found in flag: {len(flag_chars)}")
    print(f"  Sorted characters: {sorted_flag}")
    
    # ═══════════════════════════════════════════════════════════
    # STEP 5: Reverse the shuffle
    # ═══════════════════════════════════════════════════════════
    print("\n[STEP 5] Reversing shuffle permutation...")
    
    # The shuffle operation was:
    #   for i in range(30):
    #       shuffled[perm[i]] = original[i]
    #
    # So shuffled is a reordered version of the inner flag content
    # After binary search, we get the SORTED shuffled array
    # We need to reverse the permutation to get original order
    
    # Since sorted_flag contains the sorted shuffled array values,
    # and perm tells us where each original[i] ended up,
    # we can reconstruct original by:
    #   original[perm[i]] position should contain sorted_flag[i]
    
    # Wait, let me reconsider:
    # shuffled[perm[i]] = original[i] means:
    #   - original index i maps to shuffled index perm[i]
    # sorted_flag is shuffled sorted
    # We need to find which value goes to which shuffled position
    
    # Actually simpler: if we sort the original values, they become sorted_flag
    # And perm tells us: shuffled[perm[i]] = original[i]
    # So: original[i] = shuffled[perm[i]]
    # Since shuffled sorted = sorted_flag, and each position in sorted_flag
    # corresponds to a specific value...
    
    # The key insight: after shuffling, the array is sorted (because that's
    # what binary search checks against). So sorted_flag IS the shuffled array.
    # To reverse: original[i] = shuffled[perm[i]]
    
    original = ['?'] * 30
    for i in range(30):
        if perm[i] < len(sorted_flag):
            original[i] = sorted_flag[perm[i]]
    
    inner = ''.join(original)
    
    print(f"  Reversed inner content: {inner}")
    
    # ═══════════════════════════════════════════════════════════
    # STEP 6: Construct final flag
    # ═══════════════════════════════════════════════════════════
    flag = f"CTF{{{inner}}}"
    
    print("\n" + "=" * 60)
    print("[SUCCESS] FLAG EXTRACTED!")
    print("=" * 60)
    print(f"\n  FLAG: {flag}")
    print(f"  Length: {len(flag)} characters")
    print("")
    
    return flag


def verify_flag(flag):
    """Verify flag meets basic requirements"""
    print("\n[VERIFICATION]")
    
    checks = []
    
    # Length check
    if len(flag) == 35:
        checks.append(("Length = 35", "PASS"))
    else:
        checks.append(("Length = 35", f"FAIL ({len(flag)})"))
    
    # Format check
    if flag.startswith("CTF{"):
        checks.append(("Starts with CTF{", "PASS"))
    else:
        checks.append(("Starts with CTF{", "FAIL"))
    
    if flag.endswith("}"):
        checks.append(("Ends with }", "PASS"))
    else:
        checks.append(("Ends with }", "FAIL"))
    
    # Character range
    inner = flag[4:34] if len(flag) >= 34 else ""
    all_valid = all(43 <= ord(c) <= 122 for c in inner)
    if all_valid:
        checks.append(("All chars in [43,122]", "PASS"))
    else:
        checks.append(("All chars in [43,122]", "FAIL"))
    
    # Uniqueness
    if len(set(inner)) == len(inner):
        checks.append(("All chars unique", "PASS"))
    else:
        checks.append(("All chars unique", "FAIL"))
    
    print("  " + "-" * 40)
    for check, status in checks:
        symbol = "[OK]" if status == "PASS" else "[X]"
        print(f"  {symbol} {check}: {status}")
    print("  " + "-" * 40)
    
    return all(s == "PASS" for _, s in checks)


if __name__ == "__main__":
    import sys
    
    m_path = sys.argv[1] if len(sys.argv) > 1 else "../attachment/m.png"
    
    try:
        flag = solve(m_path)
        if flag:
            verify_flag(flag)
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()