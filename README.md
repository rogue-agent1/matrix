# matrix

Matrix and linear algebra calculator.

## Usage

```bash
python3 matrix.py calc "1,2;3,4"           # analyze (det, trace, rank)
python3 matrix.py mul "1,2;3,4" "5,6;7,8"  # multiply
python3 matrix.py add "1,2;3,4" "5,6;7,8"  # add
python3 matrix.py det "1,2;3,4"            # determinant
python3 matrix.py inv "1,2;3,4"            # inverse
python3 matrix.py trans "1,2,3;4,5,6"      # transpose
python3 matrix.py rref "1,2,3;4,5,6"       # row echelon form
python3 matrix.py solve "2,1;5,3" "5;14"   # solve Ax=b
```

## Features

- Pretty-printed matrix output
- Multiply, add, subtract
- Determinant, inverse, transpose
- RREF (reduced row echelon form)
- Linear system solver (Ax=b)
- Trace, rank
- Semicolon or JSON input format
- Zero dependencies
