#!/usr/bin/env python3
"""Word search puzzle generator."""
import sys, random, string

def generate(words, size=15, seed=42):
    random.seed(seed)
    grid = [[' ']*size for _ in range(size)]
    placed = []
    dirs = [(0,1),(1,0),(1,1),(1,-1),(0,-1),(-1,0),(-1,-1),(-1,1)]
    for word in sorted(words, key=len, reverse=True):
        word = word.upper()
        for _ in range(100):
            dr, dc = random.choice(dirs)
            r = random.randint(0, size-1); c = random.randint(0, size-1)
            # Check fit
            ok = True
            for i, ch in enumerate(word):
                nr, nc = r+i*dr, c+i*dc
                if not (0<=nr<size and 0<=nc<size): ok = False; break
                if grid[nr][nc] not in (' ', ch): ok = False; break
            if ok:
                for i, ch in enumerate(word):
                    grid[r+i*dr][c+i*dc] = ch
                placed.append(word); break
    # Fill blanks
    for r in range(size):
        for c in range(size):
            if grid[r][c] == ' ': grid[r][c] = random.choice(string.ascii_uppercase)
    return grid, placed

if __name__ == "__main__":
    words = sys.argv[1:] or ["PYTHON","CODE","ALGORITHM","SORT","SEARCH","STACK","QUEUE","TREE","GRAPH","HASH"]
    grid, placed = generate(words)
    for row in grid: print("  " + " ".join(row))
    print(f"\nFind these words: {', '.join(placed)}")
    print(f"Placed {len(placed)}/{len(words)} words")
