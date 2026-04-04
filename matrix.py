#!/usr/bin/env python3
"""matrix - Matrix and linear algebra calculator.

Create, manipulate, and compute with matrices. Zero dependencies.
"""

import argparse
import json
import sys
import math


class Matrix:
    def __init__(self, data):
        self.data = [list(row) for row in data]
        self.rows = len(data)
        self.cols = len(data[0]) if data else 0

    def __repr__(self):
        lines = []
        widths = [max(len(f"{self.data[r][c]:.4g}") for r in range(self.rows)) for c in range(self.cols)]
        for row in self.data:
            cells = [f"{v:.4g}".rjust(widths[i]) for i, v in enumerate(row)]
            lines.append("│ " + "  ".join(cells) + " │")
        return "\n".join(lines)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Matrix([[v * other for v in row] for row in self.data])
        assert self.cols == other.rows
        result = [[sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
                    for j in range(other.cols)] for i in range(self.rows)]
        return Matrix(result)

    def __add__(self, other):
        return Matrix([[self.data[i][j] + other.data[i][j]
                        for j in range(self.cols)] for i in range(self.rows)])

    def __sub__(self, other):
        return Matrix([[self.data[i][j] - other.data[i][j]
                        for j in range(self.cols)] for i in range(self.rows)])

    def transpose(self):
        return Matrix([[self.data[j][i] for j in range(self.rows)] for i in range(self.cols)])

    def det(self):
        assert self.rows == self.cols
        if self.rows == 1:
            return self.data[0][0]
        if self.rows == 2:
            return self.data[0][0] * self.data[1][1] - self.data[0][1] * self.data[1][0]
        total = 0
        for j in range(self.cols):
            minor = Matrix([[self.data[r][c] for c in range(self.cols) if c != j]
                            for r in range(1, self.rows)])
            total += ((-1) ** j) * self.data[0][j] * minor.det()
        return total

    def inverse(self):
        n = self.rows
        assert n == self.cols
        d = self.det()
        assert d != 0, "Singular matrix"
        if n == 1:
            return Matrix([[1 / d]])
        cofactors = []
        for i in range(n):
            row = []
            for j in range(n):
                minor = Matrix([[self.data[r][c] for c in range(n) if c != j]
                                for r in range(n) if r != i])
                row.append(((-1) ** (i + j)) * minor.det())
            cofactors.append(row)
        adj = Matrix(cofactors).transpose()
        return adj * (1 / d)

    def trace(self):
        return sum(self.data[i][i] for i in range(min(self.rows, self.cols)))

    def rref(self):
        m = Matrix([row[:] for row in self.data])
        lead = 0
        for r in range(m.rows):
            if lead >= m.cols:
                break
            i = r
            while m.data[i][lead] == 0:
                i += 1
                if i == m.rows:
                    i = r
                    lead += 1
                    if lead == m.cols:
                        return m
            m.data[i], m.data[r] = m.data[r], m.data[i]
            div = m.data[r][lead]
            m.data[r] = [v / div for v in m.data[r]]
            for i in range(m.rows):
                if i != r:
                    mult = m.data[i][lead]
                    m.data[i] = [m.data[i][j] - mult * m.data[r][j] for j in range(m.cols)]
            lead += 1
        return m

    @staticmethod
    def identity(n):
        return Matrix([[1 if i == j else 0 for j in range(n)] for i in range(n)])

    @staticmethod
    def zeros(r, c):
        return Matrix([[0] * c for _ in range(r)])


def load_matrix(s):
    """Parse matrix from string: '1,2;3,4' or JSON."""
    s = s.strip()
    if s.startswith("["):
        return Matrix(json.loads(s))
    rows = s.split(";")
    return Matrix([[float(x) for x in row.split(",")] for row in rows])


def cmd_calc(args):
    a = load_matrix(args.matrix)
    print(f"  {a.rows}×{a.cols} matrix:")
    print(a)
    print(f"\n  det: {a.det()}" if a.rows == a.cols else "")
    if a.rows == a.cols:
        print(f"  trace: {a.trace()}")
        print(f"  rank: {sum(1 for row in a.rref().data if any(abs(v) > 1e-10 for v in row))}")


def cmd_mul(args):
    a, b = load_matrix(args.a), load_matrix(args.b)
    print(Matrix.__mul__(a, b))


def cmd_add(args):
    a, b = load_matrix(args.a), load_matrix(args.b)
    print(a + b)


def cmd_det(args):
    print(load_matrix(args.matrix).det())


def cmd_inv(args):
    print(load_matrix(args.matrix).inverse())


def cmd_trans(args):
    print(load_matrix(args.matrix).transpose())


def cmd_rref(args):
    print(load_matrix(args.matrix).rref())


def cmd_solve(args):
    """Solve Ax = b using RREF on augmented matrix."""
    a = load_matrix(args.a)
    b = load_matrix(args.b)
    aug = Matrix([a.data[i] + b.data[i] for i in range(a.rows)])
    result = aug.rref()
    print("Augmented RREF:")
    print(result)
    print("\nSolution:")
    for i in range(a.rows):
        print(f"  x{i+1} = {result.data[i][-1]:.6g}")


def main():
    p = argparse.ArgumentParser(description="Matrix calculator",
        epilog='Matrix format: "1,2;3,4" (semicolon=rows, comma=cols) or JSON [[1,2],[3,4]]')
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("calc", help="Analyze matrix").add_argument("matrix")
    mp = sub.add_parser("mul", help="Multiply A × B")
    mp.add_argument("a"); mp.add_argument("b")
    ap = sub.add_parser("add", help="Add A + B")
    ap.add_argument("a"); ap.add_argument("b")
    sub.add_parser("det", help="Determinant").add_argument("matrix")
    sub.add_parser("inv", help="Inverse").add_argument("matrix")
    sub.add_parser("trans", help="Transpose").add_argument("matrix")
    sub.add_parser("rref", help="Row echelon form").add_argument("matrix")
    sp = sub.add_parser("solve", help="Solve Ax=b")
    sp.add_argument("a"); sp.add_argument("b")

    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        sys.exit(1)
    {"calc": cmd_calc, "mul": cmd_mul, "add": cmd_add, "det": cmd_det,
     "inv": cmd_inv, "trans": cmd_trans, "rref": cmd_rref, "solve": cmd_solve}[args.cmd](args)


if __name__ == "__main__":
    main()
