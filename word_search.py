#!/usr/bin/env python3
"""Word search puzzle generator and solver."""
import random
def generate(words,size=15):
    grid=[["."]*size for _ in range(size)];placed=[]
    dirs=[(0,1),(1,0),(1,1),(1,-1),(0,-1),(-1,0),(-1,-1),(-1,1)]
    for word in sorted(words,key=len,reverse=True):
        word=word.upper()
        for _ in range(100):
            d=random.choice(dirs);r=random.randint(0,size-1);c=random.randint(0,size-1)
            if _can_place(grid,word,r,c,d,size):
                for i,ch in enumerate(word): grid[r+i*d[0]][c+i*d[1]]=ch
                placed.append(word);break
    for r in range(size):
        for c in range(size):
            if grid[r][c]==".": grid[r][c]=chr(random.randint(65,90))
    return grid,placed
def _can_place(grid,word,r,c,d,size):
    for i,ch in enumerate(word):
        nr,nc=r+i*d[0],c+i*d[1]
        if nr<0 or nr>=size or nc<0 or nc>=size: return False
        if grid[nr][nc]!="." and grid[nr][nc]!=ch: return False
    return True
def solve(grid,word):
    word=word.upper();size=len(grid)
    dirs=[(0,1),(1,0),(1,1),(1,-1),(0,-1),(-1,0),(-1,-1),(-1,1)]
    for r in range(size):
        for c in range(size):
            for d in dirs:
                if _check(grid,word,r,c,d,size): return (r,c),d
    return None
def _check(grid,word,r,c,d,size):
    for i,ch in enumerate(word):
        nr,nc=r+i*d[0],c+i*d[1]
        if nr<0 or nr>=size or nc<0 or nc>=size: return False
        if grid[nr][nc]!=ch: return False
    return True
if __name__=="__main__":
    random.seed(42);words=["PYTHON","CODE","ALGORITHM","DATA","SEARCH"]
    grid,placed=generate(words,12)
    for row in grid: print(" ".join(row))
    print(f"\nPlaced: {placed}")
    for w in placed:
        loc=solve(grid,w);print(f"{w}: found at {loc}")
        assert loc is not None
    print("Word search OK")
