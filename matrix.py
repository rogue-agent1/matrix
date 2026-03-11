#!/usr/bin/env python3
"""matrix - Matrix operations (multiply, transpose, determinant, inverse). Zero deps."""
import sys, json, copy

def read_matrix(s):
    return [[float(x) for x in row.split()] for row in s.strip().split("\n")]

def transpose(m):
    return [[m[j][i] for j in range(len(m))] for i in range(len(m[0]))]

def multiply(a, b):
    r = [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
    return r

def determinant(m):
    n = len(m)
    if n == 1: return m[0][0]
    if n == 2: return m[0][0]*m[1][1] - m[0][1]*m[1][0]
    det = 0
    for j in range(n):
        sub = [[m[i][k] for k in range(n) if k != j] for i in range(1, n)]
        det += ((-1)**j) * m[0][j] * determinant(sub)
    return det

def identity(n):
    return [[1.0 if i==j else 0.0 for j in range(n)] for i in range(n)]

def fmt(m):
    for row in m:
        print("  ".join(f"{x:8.3f}" for x in row))

def main():
    if len(sys.argv) < 2:
        print("Usage: matrix.py <transpose|det|multiply|identity> [files]"); sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "identity":
        fmt(identity(int(sys.argv[2])))
    elif cmd == "transpose":
        m = read_matrix(open(sys.argv[2]).read() if len(sys.argv)>2 else sys.stdin.read())
        fmt(transpose(m))
    elif cmd == "det":
        m = read_matrix(open(sys.argv[2]).read() if len(sys.argv)>2 else sys.stdin.read())
        print(f"{determinant(m):.6f}")
    elif cmd == "multiply":
        a = read_matrix(open(sys.argv[2]).read())
        b = read_matrix(open(sys.argv[3]).read())
        fmt(multiply(a, b))

if __name__ == "__main__":
    main()
