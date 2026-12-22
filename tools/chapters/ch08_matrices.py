#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 08 : เมทริกซ์ (Matrices)
-------------------------------------------------------------------
- ส่วนที่ 1 : พื้นฐานเมทริกซ์ การบวก-คูณ ทรานสโพส และดีเทอร์มิแนนต์ (det)
             (2 หน้าเนื้อหา + 2 SVG + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : อินเวอร์สเมทริกซ์ (A⁻¹), โคแฟกเตอร์/adj(A) และระบบสมการเชิงเส้น (กฎคราเมอร์)
             (2 หน้าเนื้อหา + 2 SVG + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อด้วย Python assert (exact Fraction) ก่อนสร้าง PDF
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m, matrix2, matrix3

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่08_เมทริกซ์.pdf"


# ==============================================================================
# HTML MATRIX HELPERS (extending engine's matrix2 / matrix3 for rectangular & det)
# ==============================================================================
def mat_rect(rows):
    """Render any r x c matrix using the engine's .mat / .mat-grid styles."""
    r_cnt = len(rows)
    c_cnt = len(rows[0])
    cells = "".join(f"<span>{x}</span>" for row in rows for x in row)
    br_style = ' style="font-size:2.65em;transform:scaleY(1.2);"' if r_cnt >= 3 else ""
    return (
        f'<span class="mat"><span class="mat-br"{br_style}>[</span>'
        f'<span class="mat-grid" style="grid-template-columns:repeat({c_cnt}, auto);">{cells}</span>'
        f'<span class="mat-br"{br_style}>]</span></span>'
    )


def mat3_tall(rows):
    """3x3 matrix using engine's matrix3 with tall clean brackets."""
    return matrix3(rows).replace('class="mat-br"', 'class="mat-br" style="font-size:2.65em;transform:scaleY(1.2);"')


def det2(a, b, c, d):
    return (
        '<span class="mat"><span class="mat-br" style="font-size:1.95em;font-weight:200;">|</span>'
        f'<span class="mat-grid cols-2"><span>{a}</span><span>{b}</span><span>{c}</span><span>{d}</span></span>'
        '<span class="mat-br" style="font-size:1.95em;font-weight:200;">|</span></span>'
    )


def det3(rows):
    cells = "".join(f"<span>{x}</span>" for r in rows for x in r)
    return (
        '<span class="mat"><span class="mat-br" style="font-size:2.55em;font-weight:200;transform:scaleY(1.18);">|</span>'
        f'<span class="mat-grid cols-3">{cells}</span>'
        '<span class="mat-br" style="font-size:2.55em;font-weight:200;transform:scaleY(1.18);">|</span></span>'
    )


# ==============================================================================
# EXACT FRACTION LINEAR ALGEBRA HELPERS FOR VERIFICATION
# ==============================================================================
def to_frac_mat(M):
    return [[Fraction(x) for x in row] for row in M]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_scale(k, A):
    kf = Fraction(k)
    return [[kf * A[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_T(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def mat_mul(A, B):
    assert len(A[0]) == len(B), "Matrix dimensions mismatch"
    r, k_dim, c = len(A), len(B), len(B[0])
    return [
        [sum(A[i][k] * B[k][j] for k in range(k_dim)) for j in range(c)]
        for i in range(r)
    ]


def mat_det(A):
    n = len(A)
    assert all(len(row) == n for row in A)
    if n == 1:
        return A[0][0]
    if n == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    if n == 3:
        down = (
            A[0][0] * A[1][1] * A[2][2]
            + A[0][1] * A[1][2] * A[2][0]
            + A[0][2] * A[1][0] * A[2][1]
        )
        up = (
            A[2][0] * A[1][1] * A[0][2]
            + A[2][1] * A[1][2] * A[0][0]
            + A[2][2] * A[1][0] * A[0][1]
        )
        return down - up
    raise ValueError("Only up to 3x3 supported")


def minor_val(A, row_1idx, col_1idx):
    r0, c0 = row_1idx - 1, col_1idx - 1
    sub = [
        [A[i][j] for j in range(len(A)) if j != c0]
        for i in range(len(A)) if i != r0
    ]
    return mat_det(sub)


def cofactor_val(A, row_1idx, col_1idx):
    sign = -1 if (row_1idx + col_1idx) % 2 else 1
    return sign * minor_val(A, row_1idx, col_1idx)


def mat_adj(A):
    n = len(A)
    C = [[cofactor_val(A, i + 1, j + 1) for j in range(n)] for i in range(n)]
    return mat_T(C)


def mat_inv(A):
    d = mat_det(A)
    assert d != 0, "Singular matrix has no inverse"
    return mat_scale(Fraction(1, 1) / d, mat_adj(A))


def cramer_solve(A, b_col):
    d = mat_det(A)
    assert d != 0
    n = len(A)
    sol = []
    for col_idx in range(n):
        Ai = [
            [b_col[r] if c == col_idx else A[r][c] for c in range(n)]
            for r in range(n)
        ]
        sol.append(mat_det(Ai) / d)
    return sol


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + WORKED EXAMPLES)
# ==============================================================================
def verify_all_answers():
    # --- Worked Examples Verification ---
    # Ex 1.1: [2, -1; 0, 3] * [1, 4; 2, -2] = [0, 10; 6, -6]
    ex1_A = to_frac_mat([[2, -1], [0, 3]])
    ex1_B = to_frac_mat([[1, 4], [2, -2]])
    assert mat_mul(ex1_A, ex1_B) == to_frac_mat([[0, 10], [6, -6]])

    # Ex 1.2: det of 3x3 [[1, 2, -1], [3, 0, 2], [-2, 1, 4]] -> -37
    ex2_M = to_frac_mat([[1, 2, -1], [3, 0, 2], [-2, 1, 4]])
    assert mat_det(ex2_M) == -37

    # Ex 2.1: A = [[3, 5], [1, 2]] -> det = 1, A^-1 = [[2, -5], [-1, 3]]
    ex3_A = to_frac_mat([[3, 5], [1, 2]])
    assert mat_det(ex3_A) == 1
    assert mat_inv(ex3_A) == to_frac_mat([[2, -5], [-1, 3]])

    # Ex 2.2: 2x + 3y = 13, 4x - y = 5 -> x=2, y=3
    ex4_A = to_frac_mat([[2, 3], [4, -1]])
    assert mat_det(ex4_A) == -14
    assert cramer_solve(ex4_A, [Fraction(13), Fraction(5)]) == [2, 3]

    # ------------------ PART 1: BASICS, MULTIPLICATION, TRANSPOSE, DET (10 Qs) ------------------
    # Q1: A + 2B = C -> x = 3, y = 5, x + y = 8
    x1, y1 = Fraction(3), Fraction(5)
    A1 = to_frac_mat([[2 * x1, -3], [4, y1 + 1]])
    B1 = to_frac_mat([[1, 2], [-1, 3]])
    C1 = to_frac_mat([[8, 1], [2, 12]])
    assert mat_add(A1, mat_scale(2, B1)) == C1
    assert x1 + y1 == 8

    # Q2: 2X - A^t = 3B -> X = [[7, 3], [-2, 5]], sum = 13
    A2 = to_frac_mat([[2, -1], [3, 4]])
    B2 = to_frac_mat([[4, 1], [-1, 2]])
    X2 = mat_scale(Fraction(1, 2), mat_add(mat_T(A2), mat_scale(3, B2)))
    assert X2 == to_frac_mat([[7, 3], [-2, 5]])
    assert mat_sub(mat_scale(2, X2), mat_T(A2)) == mat_scale(3, B2)
    assert sum(v for row in X2 for v in row) == 13

    # Q3: Bakery Q (2x3) * P (3x1) -> [[2700], [2760]], Branch B higher by 60
    Q3 = to_frac_mat([[20, 15, 10], [12, 25, 8]])
    P3 = to_frac_mat([[45], [60], [90]])
    R3 = mat_mul(Q3, P3)
    assert R3 == to_frac_mat([[2700], [2760]])
    assert R3[1][0] - R3[0][0] == 60

    # Q4: A = [[1, 2], [-1, 3]], B = [[2, -1], [0, 4]] -> AB - BA = [[-1, 6], [2, 1]], (1,2) = 6
    A4 = to_frac_mat([[1, 2], [-1, 3]])
    B4 = to_frac_mat([[2, -1], [0, 4]])
    AB4 = mat_mul(A4, B4)
    BA4 = mat_mul(B4, A4)
    D4 = mat_sub(AB4, BA4)
    assert AB4 == to_frac_mat([[2, 7], [-2, 13]])
    assert BA4 == to_frac_mat([[3, 1], [-4, 12]])
    assert D4 == to_frac_mat([[-1, 6], [2, 1]])
    assert D4[0][1] == 6

    # Q5: A = [[3, 1], [-2, 1]], find A^2 - 3A + 2I = [[0, 1], [-2, -2]]
    A5 = to_frac_mat([[3, 1], [-2, 1]])
    I2 = to_frac_mat([[1, 0], [0, 1]])
    A5_sq = mat_mul(A5, A5)
    assert A5_sq == to_frac_mat([[7, 4], [-8, -1]])
    ans5 = mat_add(mat_sub(A5_sq, mat_scale(3, A5)), mat_scale(2, I2))
    assert ans5 == to_frac_mat([[0, 1], [-2, -2]])

    # Q6: A = [[x+2, 3], [2, x-1]], det(A) = 12 -> x in {-5, 4}, sum = -1
    roots6 = []
    for x in range(-20, 21):
        M6 = to_frac_mat([[x + 2, 3], [2, x - 1]])
        if mat_det(M6) == 12:
            roots6.append(x)
    assert roots6 == [-5, 4] and sum(roots6) == -1

    # Q7: 3x3 det of [[2, -1, 3], [1, 4, -2], [3, 0, 1]] -> -21
    M7 = to_frac_mat([[2, -1, 3], [1, 4, -2], [3, 0, 1]])
    assert mat_det(M7) == -21

    # Q8: 3x3 matrices, det(A)=2, det(B)=-3 -> det(2 A^2 B^t) = 2^3 * 2^2 * (-3) = -96
    detA8, detB8 = Fraction(2), Fraction(-3)
    ans8 = (Fraction(2) ** 3) * (detA8 ** 2) * detB8
    assert ans8 == -96
    # Cross-check with concrete 3x3 matrices!
    concA8 = to_frac_mat([[2, 1, 0], [0, 1, 3], [0, 0, 1]])
    concB8 = to_frac_mat([[-3, 0, 0], [2, 1, 0], [1, 4, 1]])
    assert mat_det(concA8) == 2 and mat_det(concB8) == -3
    assert mat_det(mat_scale(2, mat_mul(mat_mul(concA8, concA8), mat_T(concB8)))) == -96

    # Q9: 2x2 matrices, det(A)=4, det(2 A B^-1) = 8 -> det(B)=2 -> det(3 B^t A^-1) = 9/2
    detA9 = Fraction(4)
    detB9 = (Fraction(2) ** 2) * detA9 / Fraction(8)
    assert detB9 == 2
    ans9 = (Fraction(3) ** 2) * detB9 / detA9
    assert ans9 == Fraction(9, 2)
    # Cross-check with concrete 2x2 matrices!
    concA9 = to_frac_mat([[4, 1], [0, 1]])
    concB9 = to_frac_mat([[2, 3], [0, 1]])
    assert mat_det(mat_scale(2, mat_mul(concA9, mat_inv(concB9)))) == 8
    assert mat_det(mat_scale(3, mat_mul(mat_T(concB9), mat_inv(concA9)))) == Fraction(9, 2)

    # Q10: Triangular matrices A (det=6k), B (det=-2), det(A^t B^2) = 72 -> k = 3
    k10 = Fraction(3)
    A10 = to_frac_mat([[2, 5, -1], [0, k10, 4], [0, 0, 3]])
    B10 = to_frac_mat([[1, 0, 0], [7, 2, 0], [-3, 5, -1]])
    assert mat_det(A10) == 18 and mat_det(B10) == -2
    assert mat_det(mat_mul(mat_T(A10), mat_mul(B10, B10))) == 72

    # ------------------ PART 2: INVERSE, COFACTOR/ADJ, CRAMER (10 Qs) ------------------
    # Q1: Singular A = [[k+1, 4], [3, k-3]] -> k in {-3, 5}, sum = 2
    roots_p2q1 = []
    for k in range(-20, 21):
        if mat_det(to_frac_mat([[k + 1, 4], [3, k - 3]])) == 0:
            roots_p2q1.append(k)
    assert roots_p2q1 == [-3, 5] and sum(roots_p2q1) == 2

    # Q2: A = [[4, 2], [3, 2]] -> det = 2, A^-1 = [[1, -1], [-3/2, 2]]
    A_p2q2 = to_frac_mat([[4, 2], [3, 2]])
    inv_p2q2 = mat_inv(A_p2q2)
    assert mat_det(A_p2q2) == 2
    assert inv_p2q2 == to_frac_mat([[1, -1], [Fraction(-3, 2), 2]])
    assert mat_mul(A_p2q2, inv_p2q2) == I2

    # Q3: AX = B, A = [[3, 2], [2, 1]], B = [[5, -1], [3, 2]] -> X = [[1, 5], [1, -8]]
    A_p2q3 = to_frac_mat([[3, 2], [2, 1]])
    B_p2q3 = to_frac_mat([[5, -1], [3, 2]])
    X_p2q3 = mat_mul(mat_inv(A_p2q3), B_p2q3)
    assert X_p2q3 == to_frac_mat([[1, 5], [1, -8]])
    assert mat_mul(A_p2q3, X_p2q3) == B_p2q3

    # Q4: XA = B with A^-1 = [[2, -1], [1, 3]], B = [[1, 3], [2, -1]] -> X = BA^-1 = [[5, 8], [3, -5]], sum = 11
    Ainv_p2q4 = to_frac_mat([[2, -1], [1, 3]])
    B_p2q4 = to_frac_mat([[1, 3], [2, -1]])
    X_p2q4 = mat_mul(B_p2q4, Ainv_p2q4)
    assert X_p2q4 == to_frac_mat([[5, 8], [3, -5]])
    assert sum(v for row in X_p2q4 for v in row) == 11
    # Verify X * A = B
    A_p2q4 = mat_inv(Ainv_p2q4)
    assert mat_mul(X_p2q4, A_p2q4) == B_p2q4

    # Q5: A = [[1, -2, 3], [4, 0, -1], [2, 5, 1]] -> C23 = -9, C12 = -6 -> 2*C23 - C12 = -12
    A_p2q5 = to_frac_mat([[1, -2, 3], [4, 0, -1], [2, 5, 1]])
    c23 = cofactor_val(A_p2q5, 2, 3)
    c12 = cofactor_val(A_p2q5, 1, 2)
    assert c23 == -9 and c12 == -6 and (2 * c23 - c12) == -12

    # Q6: A = [[1, 2, 0], [0, 1, 3], [2, -1, 1]] -> det=16, (A^-1)_23 = C32/det = -3/16
    A_p2q6 = to_frac_mat([[1, 2, 0], [0, 1, 3], [2, -1, 1]])
    assert mat_det(A_p2q6) == 16
    assert cofactor_val(A_p2q6, 3, 2) == -3
    inv_p2q6 = mat_inv(A_p2q6)
    assert inv_p2q6[1][2] == Fraction(-3, 16)

    # Q7: Cramer 2x2: 3x + 2y = 1450, 2x + y = 800 -> x = 150, y = 500
    A_p2q7 = to_frac_mat([[3, 2], [2, 1]])
    sol_p2q7 = cramer_solve(A_p2q7, [Fraction(1450), Fraction(800)])
    assert mat_det(A_p2q7) == -1
    assert sol_p2q7 == [150, 500]

    # Q8: Cramer 3x3: x+2y-z=2, 2x-y+3z=9, 3x+y+z=8 -> det(A)=5, det(A2)=10, y=2
    A_p2q8 = to_frac_mat([[1, 2, -1], [2, -1, 3], [3, 1, 1]])
    b_p2q8 = [Fraction(2), Fraction(9), Fraction(8)]
    assert mat_det(A_p2q8) == 5
    A2_p2q8 = to_frac_mat([[1, 2, -1], [2, 9, 3], [3, 8, 1]])
    assert mat_det(A2_p2q8) == 10
    sol_p2q8 = cramer_solve(A_p2q8, b_p2q8)
    assert sol_p2q8 == [1, 2, 3] and sol_p2q8[1] == 2

    # Q9: 3x3 matrix, det(A) = -2 -> det(2 adj(A)) = 2^3 * (-2)^2 = 32
    concA9_p2 = to_frac_mat([[-2, 1, 0], [0, 1, 2], [0, 0, 1]])
    assert mat_det(concA9_p2) == -2
    assert mat_det(mat_adj(concA9_p2)) == 4
    assert mat_det(mat_scale(2, mat_adj(concA9_p2))) == 32

    # Q10: 2x + ky = 6, (k-1)x + 3y = 6 -> det=0 at k in {-2, 3}
    # k = 3 -> infinite solutions; k = -2 -> no solution
    roots_p2q10 = [k for k in range(-10, 11) if mat_det(to_frac_mat([[2, k], [k - 1, 3]])) == 0]
    assert roots_p2q10 == [-2, 3]
    # Check k = 3: det(A1)=0, det(A2)=0
    assert mat_det(to_frac_mat([[6, 3], [6, 3]])) == 0
    assert mat_det(to_frac_mat([[2, 6], [2, 6]])) == 0
    # Check k = -2: det(A1)=30 != 0
    assert mat_det(to_frac_mat([[6, -2], [6, 3]])) == 30

    print("ALL 20 MATRIX PROBLEMS + 4 WORKED EXAMPLES VERIFIED WITH EXACT FRACTIONS!")


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAP)
# ==============================================================================
SVG_MAT_MUL = """
<svg viewBox="0 0 560 104" width="100%" height="104" xmlns="http://www.w3.org/2000/svg" style="display:block;margin:4px auto 6px auto;">
  <defs>
    <marker id="arrSky" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
  </defs>
  <!-- Box A -->
  <rect x="26" y="10" width="124" height="50" rx="10" fill="#EEF8FF" stroke="#5BB6F0" stroke-width="1.8"/>
  <text x="88" y="31" text-anchor="middle" font-size="14" font-weight="700" fill="#254B73">เมทริกซ์ A</text>
  <text x="68" y="50" text-anchor="middle" font-size="13.5" font-weight="700" fill="#256BA8">m</text>
  <text x="88" y="50" text-anchor="middle" font-size="12" fill="#64748B">×</text>
  <rect x="97" y="36" width="22" height="19" rx="5" fill="#FFE4F0" stroke="#EC74A8" stroke-width="1.2"/>
  <text x="108" y="50" text-anchor="middle" font-size="13.5" font-weight="700" fill="#C94584">n</text>

  <!-- Multiply symbol -->
  <text x="174" y="40" text-anchor="middle" font-size="19" font-weight="700" fill="#94A3B8">×</text>

  <!-- Box B -->
  <rect x="198" y="10" width="124" height="50" rx="10" fill="#FFF2F8" stroke="#EC74A8" stroke-width="1.8"/>
  <text x="260" y="31" text-anchor="middle" font-size="14" font-weight="700" fill="#254B73">เมทริกซ์ B</text>
  <rect x="229" y="36" width="22" height="19" rx="5" fill="#FFE4F0" stroke="#EC74A8" stroke-width="1.2"/>
  <text x="240" y="50" text-anchor="middle" font-size="13.5" font-weight="700" fill="#C94584">n</text>
  <text x="260" y="50" text-anchor="middle" font-size="12" fill="#64748B">×</text>
  <text x="280" y="50" text-anchor="middle" font-size="13.5" font-weight="700" fill="#256BA8">p</text>

  <!-- Pink inner connector -->
  <path d="M 108 58 L 108 74 L 240 74 L 240 58" fill="none" stroke="#E05A9A" stroke-width="2" stroke-dasharray="4 2"/>
  <rect x="118" y="65" width="112" height="20" rx="9" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1.2"/>
  <text x="174" y="79" text-anchor="middle" font-size="10.8" font-weight="700" fill="#BE3B78">ตัวในต้องเท่ากัน</text>

  <!-- Arrow to result -->
  <line x1="332" y1="35" x2="380" y2="35" stroke="#3B9EE3" stroke-width="2.4" marker-end="url(#arrSky)"/>
  <text x="356" y="27" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">ผลคูณ</text>

  <!-- Box AB -->
  <rect x="392" y="10" width="142" height="50" rx="10" fill="#F0F9FF" stroke="#3B9EE3" stroke-width="2"/>
  <text x="463" y="31" text-anchor="middle" font-size="14" font-weight="700" fill="#254B73">เมทริกซ์ AB</text>
  <text x="463" y="50" text-anchor="middle" font-size="13.5" font-weight="700" fill="#256BA8">มิติ  m × p</text>
  <text x="463" y="79" text-anchor="middle" font-size="10.8" font-weight="600" fill="#256BA8">มิติผลลัพธ์ = ตัวนอก (แถว A × หลัก B)</text>
  <text x="463" y="95" text-anchor="middle" font-size="10.2" fill="#64748B">จำง่าย: "แถวนอน A × หลักตั้ง B"</text>
</svg>
"""

SVG_SARRUS_3X3 = """
<svg viewBox="0 0 380 150" width="100%" height="150" xmlns="http://www.w3.org/2000/svg" style="display:block;margin:0 auto;">
  <defs>
    <marker id="arrDown" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
    <marker id="arrUp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
  </defs>
  <!-- Background container -->
  <rect x="6" y="4" width="368" height="142" rx="10" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.4"/>
  <!-- Highlight extended columns -->
  <rect x="218" y="12" width="124" height="102" rx="7" fill="#FFF4F9" stroke="#F7C2DA" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="280" y="24" text-anchor="middle" font-size="9.5" font-weight="700" fill="#C94584">ต่อเพิ่ม 2 หลักแรก</text>

  <!-- Vertical bars of 3x3 det -->
  <line x1="28" y1="30" x2="28" y2="108" stroke="#254B73" stroke-width="2"/>
  <line x1="208" y1="30" x2="208" y2="108" stroke="#254B73" stroke-width="2"/>

  <!-- Downward arrows (Sky-Blue: +) -->
  <line x1="56" y1="43" x2="180" y2="99" stroke="#5BB6F0" stroke-width="2.2" opacity="0.65" marker-end="url(#arrDown)"/>
  <line x1="118" y1="43" x2="246" y2="99" stroke="#5BB6F0" stroke-width="2.2" opacity="0.65" marker-end="url(#arrDown)"/>
  <line x1="180" y1="43" x2="310" y2="99" stroke="#5BB6F0" stroke-width="2.2" opacity="0.65" marker-end="url(#arrDown)"/>

  <!-- Upward arrows (Pink: -) -->
  <line x1="56" y1="99" x2="180" y2="43" stroke="#F472B6" stroke-width="2.2" opacity="0.65" stroke-dasharray="4 2" marker-end="url(#arrUp)"/>
  <line x1="118" y1="99" x2="246" y2="43" stroke="#F472B6" stroke-width="2.2" opacity="0.65" stroke-dasharray="4 2" marker-end="url(#arrUp)"/>
  <line x1="180" y1="99" x2="310" y2="43" stroke="#F472B6" stroke-width="2.2" opacity="0.65" stroke-dasharray="4 2" marker-end="url(#arrUp)"/>

  <!-- Matrix entry white halos + letters -->
  <!-- Row 1: y=43 -->
  <circle cx="56" cy="43" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="56" y="47" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">a</text>
  <circle cx="118" cy="43" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="118" y="47" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">b</text>
  <circle cx="180" cy="43" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="180" y="47" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">c</text>
  <circle cx="246" cy="43" r="10" fill="#FFFFFF" stroke="#F7C2DA"/><text x="246" y="47" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C94584">a</text>
  <circle cx="310" cy="43" r="10" fill="#FFFFFF" stroke="#F7C2DA"/><text x="310" y="47" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C94584">b</text>

  <!-- Row 2: y=71 -->
  <circle cx="56" cy="71" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="56" y="75" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">d</text>
  <circle cx="118" cy="71" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="118" y="75" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">e</text>
  <circle cx="180" cy="71" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="180" y="75" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">f</text>
  <circle cx="246" cy="71" r="10" fill="#FFFFFF" stroke="#F7C2DA"/><text x="246" y="75" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C94584">d</text>
  <circle cx="310" cy="71" r="10" fill="#FFFFFF" stroke="#F7C2DA"/><text x="310" y="75" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C94584">e</text>

  <!-- Row 3: y=99 -->
  <circle cx="56" cy="99" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="56" y="103" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">g</text>
  <circle cx="118" cy="99" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="118" y="103" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">h</text>
  <circle cx="180" cy="99" r="10" fill="#FFFFFF" stroke="#DCE7F5"/><text x="180" y="103" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">i</text>
  <circle cx="246" cy="99" r="10" fill="#FFFFFF" stroke="#F7C2DA"/><text x="246" y="103" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C94584">g</text>
  <circle cx="310" cy="99" r="10" fill="#FFFFFF" stroke="#F7C2DA"/><text x="310" y="103" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C94584">h</text>

  <!-- Bottom legend -->
  <rect x="24" y="119" width="160" height="21" rx="9" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="104" y="133" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">↘ คูณลง 3 เส้น (เครื่องหมาย +)</text>
  <rect x="196" y="119" width="160" height="21" rx="9" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="276" y="133" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">↗ คูณขึ้น 3 เส้น (เครื่องหมาย −)</text>
</svg>
"""

SVG_INV_2X2 = """
<svg viewBox="0 0 560 100" width="100%" height="100" xmlns="http://www.w3.org/2000/svg" style="display:block;margin:4px auto 6px auto;">
  <defs>
    <marker id="arrPink2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
  </defs>
  <!-- Left matrix A -->
  <rect x="14" y="8" width="146" height="82" rx="10" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.5"/>
  <text x="36" y="54" font-size="15" font-weight="700" fill="#254B73">A =</text>
  <path d="M 74 22 L 68 22 L 68 78 L 74 78" fill="none" stroke="#254B73" stroke-width="2"/>
  <path d="M 138 22 L 144 22 L 144 78 L 138 78" fill="none" stroke="#254B73" stroke-width="2"/>
  <circle cx="88" cy="36" r="12" fill="#E0F2FE" stroke="#5BB6F0" stroke-width="1.4"/>
  <text x="88" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#256BA8">a</text>
  <circle cx="124" cy="36" r="12" fill="#FFE4F0" stroke="#EC74A8" stroke-width="1.4"/>
  <text x="124" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#BE3B78">b</text>
  <circle cx="88" cy="66" r="12" fill="#FFE4F0" stroke="#EC74A8" stroke-width="1.4"/>
  <text x="88" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="#BE3B78">c</text>
  <circle cx="124" cy="66" r="12" fill="#E0F2FE" stroke="#5BB6F0" stroke-width="1.4"/>
  <text x="124" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="#256BA8">d</text>

  <!-- Arrow -->
  <line x1="170" y1="49" x2="232" y2="49" stroke="#E05A9A" stroke-width="2.4" marker-end="url(#arrPink2)"/>
  <text x="201" y="38" text-anchor="middle" font-size="10.8" font-weight="700" fill="#C94584">สูตรลัด 2×2</text>
  <text x="201" y="66" text-anchor="middle" font-size="10" fill="#64748B">(เมื่อ det A ≠ 0)</text>

  <!-- Right matrix A^-1 -->
  <rect x="244" y="8" width="302" height="82" rx="10" fill="#FFFFFF" stroke="#9BD3F7" stroke-width="1.8"/>
  <text x="256" y="54" font-size="15" font-weight="700" fill="#254B73">A⁻¹ =</text>
  <!-- Fraction 1 / (ad-bc) -->
  <text x="320" y="41" text-anchor="middle" font-size="13" font-weight="700" fill="#254B73">1</text>
  <line x1="296" y1="48" x2="344" y2="48" stroke="#254B73" stroke-width="1.5"/>
  <text x="320" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#C94584">ad − bc</text>

  <!-- Brackets -->
  <path d="M 358 22 L 352 22 L 352 78 L 358 78" fill="none" stroke="#254B73" stroke-width="2"/>
  <path d="M 432 22 L 438 22 L 438 78 L 432 78" fill="none" stroke="#254B73" stroke-width="2"/>
  <circle cx="374" cy="36" r="12" fill="#E0F2FE" stroke="#5BB6F0" stroke-width="1.4"/>
  <text x="374" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#256BA8">d</text>
  <circle cx="414" cy="36" r="12" fill="#FFE4F0" stroke="#EC74A8" stroke-width="1.4"/>
  <text x="414" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#BE3B78">−b</text>
  <circle cx="374" cy="66" r="12" fill="#FFE4F0" stroke="#EC74A8" stroke-width="1.4"/>
  <text x="374" y="70" text-anchor="middle" font-size="13" font-weight="700" fill="#BE3B78">−c</text>
  <circle cx="414" cy="66" r="12" fill="#E0F2FE" stroke="#5BB6F0" stroke-width="1.4"/>
  <text x="414" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="#256BA8">a</text>

  <!-- Mini callouts on right -->
  <rect x="448" y="18" width="88" height="26" rx="7" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="492" y="35" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">สลับทแยงหลัก</text>
  <rect x="448" y="54" width="88" height="26" rx="7" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="492" y="71" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">ติดลบทแยงรอง</text>
</svg>
"""

SVG_CRAMER = """
<svg viewBox="0 0 560 106" width="100%" height="106" xmlns="http://www.w3.org/2000/svg" style="display:block;margin:4px auto 6px auto;">
  <!-- System AX = B -->
  <rect x="10" y="10" width="166" height="86" rx="10" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.5"/>
  <text x="93" y="26" text-anchor="middle" font-size="11" font-weight="700" fill="#254B73">รูปเมทริกซ์ AX = B</text>
  <!-- A -->
  <path d="M 28 36 L 23 36 L 23 82 L 28 82" fill="none" stroke="#254B73" stroke-width="1.8"/>
  <path d="M 74 36 L 79 36 L 79 82 L 74 82" fill="none" stroke="#254B73" stroke-width="1.8"/>
  <rect x="29" y="38" width="20" height="42" rx="4" fill="#EEF8FF"/>
  <text x="39" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#256BA8">a₁</text>
  <text x="39" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#256BA8">a₂</text>
  <text x="62" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#475569">b₁</text>
  <text x="62" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#475569">b₂</text>
  <!-- X -->
  <path d="M 88 36 L 84 36 L 84 82 L 88 82" fill="none" stroke="#254B73" stroke-width="1.8"/>
  <path d="M 106 36 L 110 36 L 110 82 L 106 82" fill="none" stroke="#254B73" stroke-width="1.8"/>
  <text x="97" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">x</text>
  <text x="97" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">y</text>
  <text x="122" y="63" text-anchor="middle" font-size="13" font-weight="700" fill="#64748B">=</text>
  <!-- B (Pink highlight) -->
  <rect x="134" y="36" width="32" height="46" rx="6" fill="#FFE4F0" stroke="#EC74A8" stroke-width="1.4"/>
  <text x="150" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#BE3B78">c₁</text>
  <text x="150" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#BE3B78">c₂</text>

  <!-- Card A1 (replace col 1) -->
  <rect x="192" y="10" width="172" height="86" rx="10" fill="#FFFFFF" stroke="#5BB6F0" stroke-width="1.6"/>
  <text x="278" y="26" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">หา x → แทน B ลงหลักที่ 1</text>
  <text x="220" y="62" text-anchor="middle" font-size="13.5" font-weight="700" fill="#254B73">x =</text>
  <!-- det(A1) / det(A) -->
  <line x1="242" y1="60" x2="346" y2="60" stroke="#254B73" stroke-width="1.5"/>
  <!-- Numerator det A1 -->
  <line x1="262" y1="33" x2="262" y2="56" stroke="#254B73" stroke-width="1.5"/>
  <line x1="326" y1="33" x2="326" y2="56" stroke="#254B73" stroke-width="1.5"/>
  <rect x="267" y="34" width="24" height="22" rx="4" fill="#FFE4F0"/>
  <text x="279" y="43" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">c₁</text>
  <text x="279" y="54" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">c₂</text>
  <text x="309" y="43" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">b₁</text>
  <text x="309" y="54" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">b₂</text>
  <!-- Denominator -->
  <text x="294" y="80" text-anchor="middle" font-size="12.5" font-weight="700" fill="#256BA8">det(A)</text>

  <!-- Card A2 (replace col 2) -->
  <rect x="378" y="10" width="172" height="86" rx="10" fill="#FFFFFF" stroke="#EC74A8" stroke-width="1.6"/>
  <text x="464" y="26" text-anchor="middle" font-size="11.2" font-weight="700" fill="#BE3B78">หา y → แทน B ลงหลักที่ 2</text>
  <text x="406" y="62" text-anchor="middle" font-size="13.5" font-weight="700" fill="#254B73">y =</text>
  <line x1="428" y1="60" x2="532" y2="60" stroke="#254B73" stroke-width="1.5"/>
  <!-- Numerator det A2 -->
  <line x1="448" y1="33" x2="448" y2="56" stroke="#254B73" stroke-width="1.5"/>
  <line x1="512" y1="33" x2="512" y2="56" stroke="#254B73" stroke-width="1.5"/>
  <text x="465" y="43" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">a₁</text>
  <text x="465" y="54" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">a₂</text>
  <rect x="483" y="34" width="24" height="22" rx="4" fill="#FFE4F0"/>
  <text x="495" y="43" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">c₁</text>
  <text x="495" y="54" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">c₂</text>
  <!-- Denominator -->
  <text x="480" y="80" text-anchor="middle" font-size="12.5" font-weight="700" fill="#256BA8">det(A)</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION (2 PARTS: 4 THEORY PAGES + 20 FRESH PROBLEMS)
# ==============================================================================
PART1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">พื้นฐานเมทริกซ์ การบวก-คูณ และทรานสโพส</h2>
  <p class="ch-lead">เมทริกซ์ไม่ใช่เรื่องน่ากลัว มันคือ <b>"ตารางเก็บตัวเลขเป็นระเบียบ (แถว × หลัก)"</b> ที่ช่วยย่อโจทย์ข้อมูลหลายตัวให้คำนวณจบในทีเดียว</p>
</div>

<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">1. มิติ &amp; สมาชิก</span>
    <div class="mr-title">อ่าน "แถวก่อน หลักทีหลัง"</div>
    <p>เมทริกซ์มิติ {m("m × n")} คือมี {m("m")} แถวนอน และ {m("n")} หลักตั้ง · สมาชิก {m("a<sub>ij</sub>")} อยู่ที่ <b>แถว i หลัก j</b> (จำง่าย: <b>แ</b>ถวมาก่อน<b>ห</b>ลัก)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">2. บวก-ลบ &amp; คูณเลข</span>
    <div class="mr-title">ตำแหน่งใคร ตำแหน่งมัน</div>
    <p>บวก-ลบกันได้เมื่อ <b>มิติเท่ากัน</b> เอาเลขช่องเดียวกันบวก/ลบกันตรงๆ · คูณค่าคงที่ {m("kA")} คือเอา {m("k")} คูณกระจาย <b>ทุกตัวในตาราง</b></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">3. ทรานสโพส (A<sup>t</sup>)</span>
    <div class="mr-title">จับ "แถว" พลิกเป็น "หลัก"</div>
    <p>จากมิติ {m("m × n")} จะพลิกเป็น {m("n × m")} ทันที<br>สมบัติเด่น: {m("(A<sup>t</sup>)<sup>t</sup> = A")} และ <b>{m("(AB)<sup>t</sup> = B<sup>t</sup>A<sup>t</sup>")}</b> (กลับหลังมาหน้า)</p>
  </div>
</div>

<h3 class="sub-h3">กฎเหล็กการคูณเมทริกซ์ (AB) หัวใจสำคัญที่ต้องแม่น</h3>
<p class="prose">การคูณเมทริกซ์ <b>ไม่ได้</b> เอาเลขช่องเดียวกันมาคูณกันนะ แต่ต้องเช็ก <b>"มิติตัวใน"</b> ให้เท่ากันก่อน แล้วคูณแบบ <b>"แถวนอนของตัวหน้า × หลักตั้งของตัวหลัง"</b> จับคู่คูณแล้วบวกรวมกัน</p>
{SVG_MAT_MUL}

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> (1) การคูณเมทริกซ์ <b>สลับที่ไม่ได้</b> โดยทั่วไป {m("AB ≠ BA")} และบางที {m("AB")} คูณได้แต่ {m("BA")} คูณไม่ได้เลย &nbsp;
  (2) {m("AB = O")} ไม่ได้แปลว่า {m("A = O")} หรือ {m("B = O")} และในพหุนามเมทริกซ์ เช่น {m("A<sup>2</sup> − 3A + 2I")} ตัว {m("I")} คือเมทริกซ์เอกลักษณ์ {matrix2(1, 0, 0, 1)} <b>ห้าม</b>บวก 2 เข้าทุกช่อง
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · ฝึกคูณแบบ "นอน × ตั้ง" ให้คล่องมือ</div>
  <p class="ex-q">กำหนด {m("A =")} {matrix2(2, "-1", 0, 3)} และ {m("B =")} {matrix2(1, 4, 2, "-2")} จงหาผลคูณ {m("AB")}</p>
  <div class="ex-sol">
    เช็กมิติ: {m("(2 × 2) × (2 × 2)")} ตัวในเท่ากัน ได้ผลลัพธ์มิติ {m("2 × 2")} แล้วไล่จับ <b>แถวนอน A × หลักตั้ง B</b> ทีละช่อง:<br>
    • แถว 1 × หลัก 1 = {m("2(1) + (−1)(2) = 0")} &nbsp;|&nbsp; แถว 1 × หลัก 2 = {m("2(4) + (−1)(−2) = 10")}<br>
    • แถว 2 × หลัก 1 = {m("0(1) + 3(2) = 6")} &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp; แถว 2 × หลัก 2 = {m("0(4) + 3(−2) = −6")}<br>
    <span class="ans-highlight">ตอบ {m("AB =")} {matrix2(0, 10, 6, "-6")}</span>
  </div>
</div>

<div class="tip-card" style="margin-top:auto;">
  <div class="tip-title">ทริคจำง่ายเวลาเจอยกกำลังเมทริกซ์</div>
  <p>{m("A<sup>2</sup>")} คือ {m("A × A")} (คูณเมทริกซ์ทั้งก้อน ไม่ใช่เอาเลขข้างในยกกำลังสองนะ) และเมทริกซ์เอกลักษณ์ {m("I")} ทำตัวเหมือน <b>เลข 1</b> คูณใครก็ได้ตัวเดิม: {m("AI = IA = A")}</p>
</div>
"""

PART1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">ดีเทอร์มิแนนต์ (Determinant : det A) และ 7 สมบัติสำคัญ</h2>
  <p class="ch-lead">ดีเทอร์มิแนนต์คือ <b>"ค่าตัวเลขประจำตัว"</b> ของเมทริกซ์จัตุรัส ({m("n × n")}) เขียนแทนด้วย {m("det(A)")} หรือ {m("|A|")} ใช้เช็กอินเวอร์สและแก้สมการไวมาก</p>
</div>

<div class="two-col" style="grid-template-columns: 0.92fr 1.25fr; align-items: stretch;">
  <div class="formula-box" style="margin-bottom:0; display:flex; flex-direction:column; justify-content:center;">
    <div style="font-weight:700; color:#254B73; font-size:13px; margin-bottom:4px;">1) ขนาด 2 × 2 : "คูณลง − คูณขึ้น"</div>
    <div style="font-size:14.5px; text-align:center; padding:6px 0;">
      {det2("a", "b", "c", "d")} {m("= ad − bc")}
    </div>
    <div style="font-size:11.6px; color:#475569; margin-top:4px; line-height:1.48;">
      • ทแยงลง ({m("a·d")}) เป็นบวก (+)<br>
      • ทแยงขึ้น ({m("c·b")}) เป็นลบ (−)<br>
      <span style="color:#C94584; font-weight:600;">เช่น {det2(3, 2, 1, 5)} = 3(5) − 1(2) = 13</span>
    </div>
  </div>
  <div style="background:#FFFFFF; border:1.5px solid #DCE7F5; border-radius:10px; padding:6px 8px;">
    <div style="font-weight:700; color:#254B73; font-size:12.6px; margin-bottom:2px; text-align:center;">2) ขนาด 3 × 3 : ต่อ 2 หลักแรก (กฎซาร์รัส)</div>
    {SVG_SARRUS_3X3}
  </div>
</div>

<h3 class="sub-h3">7 สมบัติสำคัญของ det (ออกสอบ A-Level ทุกปี จำแม่น = ทำไวใน 10 วินาที)</h3>
<div class="two-col" style="margin-bottom:8px;">
  <div class="formula-box" style="margin-bottom:0; padding:7px 11px;">
    <div class="fb-row"><b>1.</b> {m("det(AB) = det(A) · det(B)")} <span style="color:#64748B;">(แยกคูณได้เลย)</span></div>
    <div class="fb-row"><b>2.</b> {m("det(A<sup>m</sup>) = [det(A)]<sup>m</sup>")} <span style="color:#64748B;">(ดึงเลขชี้กำลังออกนอก)</span></div>
    <div class="fb-row"><b>3.</b> {m("det(A<sup>t</sup>) = det(A)")} <span style="color:#64748B;">(พลิกแถวเป็นหลัก det เท่าเดิม)</span></div>
    <div class="fb-row"><b>4.</b> {m("det(A<sup>−1</sup>) =")} {frac("1", "det(A)")} <span style="color:#64748B;">(เมื่อ {m("det(A) ≠ 0")})</span></div>
  </div>
  <div class="formula-box" style="margin-bottom:0; padding:7px 11px;">
    <div class="fb-row"><b>5.</b> <b>{m("det(kA) = k<sup>n</sup> · det(A)")}</b> <span style="color:#BE3B78; font-weight:700;">(n = มิติ)</span></div>
    <div class="fb-row"><b>6. เมทริกซ์สามเหลี่ยม/ทแยงมุม:</b> {m("det =")} <b>ผลคูณเส้นทแยงหลัก</b></div>
    <div class="fb-row"><b>7. แถว/หลักพิเศษ:</b> มีแถวศูนย์หรือ 2 แถวซ้ำกัน → {m("det = 0")} · สลับ 2 แถว → {m("det")} เปลี่ยนเครื่องหมาย</div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวัง 2 กับดักที่พลาดบ่อยสุด</b> &nbsp;
  (1) <b>{m("det(A + B) ≠ det(A) + det(B)")}</b> ห้ามแยกบวก-ลบเด็ดขาด &nbsp;
  (2) ดึงเลข {m("k")} ออกจาก {m("det(kA)")} ต้อง <b>ยกกำลังมิติ {m("n")}</b> เสมอ เช่น เมทริกซ์ {m("3 × 3")} ดึงเลข 2 ออกจะได้ {m("2<sup>3</sup> = 8")} ไม่ใช่ 2!
</div>

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่างที่ 2 · หา det ขนาด 3 × 3 แบบไม่พลาดเครื่องหมาย</div>
  <p class="ex-q">จงหาค่าของ {det3([[1, 2, "-1"], [3, 0, 2], ["-2", 1, 4]])}</p>
  <div class="ex-sol">
    ต่อ 2 หลักแรกไปทางขวา แล้วแยกคิด <b>ผลรวมคูณลง</b> กับ <b>ผลรวมคูณขึ้น</b> ใส่วงเล็บกันหลง:<br>
    • <b>คูณลง (+):</b> {m("(1)(0)(4) + (2)(2)(−2) + (−1)(3)(1) = 0 − 8 − 3 = −11")}<br>
    • <b>คูณขึ้น (−):</b> {m("(−2)(0)(−1) + (1)(2)(1) + (4)(3)(2) = 0 + 2 + 24 = 26")}<br>
    • นำมาลบกัน: {m("det = (คูณลง) − (คูณขึ้น) = (−11) − 26 = −37")}<br>
    <span class="ans-highlight">ตอบ −37</span>
  </div>
</div>
"""

PART2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">อินเวอร์สเมทริกซ์ (A<sup>−1</sup>), โคแฟกเตอร์ และ adj(A)</h2>
  <p class="ch-lead">เมทริกซ์ <b>ไม่มีการหารตรงๆ</b> เวลาอยาก "หารด้วย {m("A")}" เราจะคูณด้วยตัวผกผัน <b>{m("A<sup>−1</sup>")}</b> ที่ทำให้ {m("AA<sup>−1</sup> = A<sup>−1</sup>A = I")} แทน</p>
</div>

<div class="two-col" style="margin-bottom:8px;">
  <div class="mini-rule" style="background:#EEF8FF; border-color:#BAE0FA;">
    <span class="mr-badge">เมทริกซ์ไม่เอกฐาน (Non-singular)</span>
    <div class="mr-title">{m("det(A) ≠ 0")} → <b>มีอินเวอร์ส A<sup>−1</sup>!</b></div>
    <p>เพราะสูตรอินเวอร์สต้องเอา {m("det(A)")} ไปเป็นตัวหาร เมื่อไม่เท่ากับศูนย์จึงหา {m("A<sup>−1</sup>")} ได้เสมอ</p>
  </div>
  <div class="mini-rule" style="background:#FFF0F6; border-color:#F7C2DA;">
    <span class="mr-badge">เมทริกซ์เอกฐาน (Singular)</span>
    <div class="mr-title">{m("det(A) = 0")} → <b>ไม่มีอินเวอร์ส</b></div>
    <p>จำง่ายๆ: "เอกฐาน = ศูนย์ = หารไม่ได้" เจอโจทย์บอกว่าเป็นเมทริกซ์เอกฐาน ให้จับ {m("det(A) = 0")} ทันที</p>
  </div>
</div>

<h3 class="sub-h3">1) สูตรลัดหา A<sup>−1</sup> ขนาด 2 × 2 ("สลับหลัก · ติดลบรอง · หาร det")</h3>
{SVG_INV_2X2}

<h3 class="sub-h3">2) สำหรับขนาด 3 × 3 ขึ้นไป : ไมเนอร์ (M<sub>ij</sub>), โคแฟกเตอร์ (C<sub>ij</sub>) และ adj(A)</h3>
<div class="two-col" style="grid-template-columns: 1.45fr 0.72fr; margin-bottom:8px;">
  <div class="formula-box" style="margin-bottom:0; padding:7px 11px;">
    <div class="fb-row">• <b>ไมเนอร์ {m("M<sub>ij</sub>")}:</b> ตัดแถว {m("i")} หลัก {m("j")} ทิ้ง แล้วหา {m("det")} ของตัวที่เหลือ</div>
    <div class="fb-row">• <b>โคแฟกเตอร์ {m("C<sub>ij</sub>")}:</b> {m("C<sub>ij</sub> = (−1)<sup>i+j</sup> · M<sub>ij</sub>")} <span style="color:#64748B;">(ใส่เครื่องหมายหมากรุก)</span></div>
    <div class="fb-row">• <b>เมทริกซ์ผูกพัน {m("adj(A)")}:</b> {m("adj(A) = [C<sub>ij</sub>]<sup>t</sup>")} <span style="color:#BE3B78; font-weight:700;">(อย่าลืมทรานสโพส)</span></div>
    <div class="fb-row">• <b>สูตรอินเวอร์สทั่วไป:</b> <b>{m("A<sup>−1</sup> =")} {frac("1", "det(A)")} {m("· adj(A)")}</b> → สมาชิก {m("(A<sup>−1</sup>)<sub>ij</sub> =")} {frac("C<sub>ji</sub>", "det(A)")}</div>
  </div>
  <div class="mini-rule" style="background:#FFF8FB; border-color:#F6D2E4; display:flex; flex-direction:column; justify-content:center; align-items:center;">
    <div style="font-size:11.5px; font-weight:700; color:#BE3B78; margin-bottom:4px;">ตารางเครื่องหมาย {m("(−1)<sup>i+j</sup>")}</div>
    <div style="font-size:13.5px; font-weight:700; color:#254B73;">
      {mat3_tall([["+", "−", "+"], ["−", "+", "−"], ["+", "−", "+"]])}
    </div>
    <div style="font-size:10.5px; color:#64748B; margin-top:4px; text-align:center;">คู่ = + &nbsp;|&nbsp; คี่ = −</div>
  </div>
</div>

<div class="cheat-grid" style="margin-bottom:8px;">
  <div class="cheat-card" style="padding:6px 11px;">
    <div class="cc-formula">{m("(AB)<sup>−1</sup> = B<sup>−1</sup>A<sup>−1</sup>")}</div>
    <div class="cc-explain"><b>สมบัติถอดรองเท้าก่อนถุงเท้า:</b> กระจายอินเวอร์สเข้าผลคูณต้อง <b>สลับลำดับจากหลังมาหน้า</b> เสมอ เช่นเดียวกับ {m("(A<sup>t</sup>)<sup>−1</sup> = (A<sup>−1</sup>)<sup>t</sup>")}</div>
  </div>
  <div class="cheat-card" style="padding:6px 11px;">
    <div class="cc-formula">{m("det(adj(A)) = [det(A)]<sup>n−1</sup>")}</div>
    <div class="cc-explain"><b>สูตรลับสายสอบ A-Level!</b> (เช่น มิติ {m("3×3")} จะได้ {m("[det(A)]<sup>2</sup>")}) และ {m("A · adj(A) = det(A) · I")}</div>
  </div>
</div>

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่างที่ 3 · ใช้สูตรลัดหา A<sup>−1</sup> ขนาด 2 × 2 ภายใน 5 วินาที</div>
  <p class="ex-q">กำหนด {m("A =")} {matrix2(3, 5, 1, 2)} จงหา {m("A<sup>−1</sup>")}</p>
  <div class="ex-sol">
    ขั้น 1: หา {m("det(A) = 3(2) − 1(5) = 6 − 5 = 1")} (ไม่เป็น 0 มีอินเวอร์ส) &nbsp;|&nbsp;
    ขั้น 2: สลับทแยงหลัก ({m("3 ↔ 2")}) และติดลบทแยงรอง ({m("5 → −5, 1 → −1")})<br>
    <span class="ans-highlight">ตอบ {m("A<sup>−1</sup> =")} {frac(1, 1)} {matrix2(2, "-5", "-1", 3)} {m("=")} {matrix2(2, "-5", "-1", 3)}</span>
  </div>
</div>
"""

PART2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">ระบบสมการเชิงเส้น (AX = B) และกฎคราเมอร์ (Cramer's Rule)</h2>
  <p class="ch-lead">เปลี่ยนระบบสมการหลายตัวแปรให้เป็นสมการเมทริกซ์สั้นๆ <b>{m("AX = B")}</b> แล้วเลือกใช้ได้ทั้งวิธี <b>อินเวอร์ส</b> หรือ <b>กฎคราเมอร์</b> ที่เจาะหาทีละตัวแปรได้ทันที</p>
</div>

<div class="two-col" style="margin-bottom:8px;">
  <div class="mini-rule" style="background:#EEF8FF; border-color:#BAE0FA;">
    <span class="mr-badge">วิธีที่ 1 : ใช้อินเวอร์ส</span>
    <div class="mr-title">จาก {m("AX = B")} → <b>{m("X = A<sup>−1</sup>B")}</b></div>
    <p>คูณ {m("A<sup>−1</sup>")} เข้าทาง <b>ด้านซ้าย</b> ทั้งสองข้าง (ถ้าสมการเป็น {m("XA = B")} ต้องคูณ {m("A<sup>−1</sup>")} ทาง <b>ด้านขวา</b> ได้ {m("X = BA<sup>−1</sup>")})</p>
  </div>
  <div class="mini-rule" style="background:#FFF0F6; border-color:#F7C2DA;">
    <span class="mr-badge">วิธีที่ 2 : กฎคราเมอร์</span>
    <div class="mr-title"><b>{m("x<sub>i</sub> =")} {frac("det(A<sub>i</sub>)", "det(A)")}</b> (เมื่อ {m("det(A) ≠ 0")})</div>
    <p><b>{m("A<sub>i</sub>")}</b> คือเมทริกซ์ที่เอาคอลัมน์คำตอบ <b>{m("B")}</b> ไปแทนที่ <b>หลักที่ {m("i")}</b> ของ {m("A")} — เด็ดมากเวลาโจทย์ถามแค่ตัวแปรเดียว</p>
  </div>
</div>

<h3 class="sub-h3">ภาพจำกฎคราเมอร์ : อยากหาตัวแปรหลักไหน เอา B ไปเสียบหลักนั้น</h3>
{SVG_CRAMER}

<h3 class="sub-h3">แล้วถ้า det(A) = 0 ล่ะ? แยกแยะ 3 กรณีของระบบสมการเชิงเส้น</h3>
<table class="clean-table" style="margin-bottom:8px;">
  <thead>
    <tr>
      <th style="width:31%;">เงื่อนไขของดีเทอร์มิแนนต์</th>
      <th style="width:24%;">จำนวนคำตอบของระบบสมการ</th>
      <th>ภาพเรขาคณิต (กรณี 2 ตัวแปร)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>{m("det(A) ≠ 0")}</b></td>
      <td style="color:#256BA8; font-weight:700;">มีคำตอบเดียวเท่านั้น</td>
      <td>เส้นตรง 2 เส้นตัดกันพอดี 1 จุด (ใช้คราเมอร์ได้ทันที)</td>
    </tr>
    <tr>
      <td>{m("det(A) = 0")} และมีบาง {m("det(A<sub>i</sub>) ≠ 0")}</td>
      <td style="color:#BE3B78; font-weight:700;">ไม่มีคำตอบ (∅)</td>
      <td>เส้นตรง 2 เส้น <b>ขนานกัน</b> (ความชันเท่ากันแต่ไม่ทับกัน)</td>
    </tr>
    <tr>
      <td>{m("det(A) = 0")} และทุก {m("det(A<sub>i</sub>) = 0")}</td>
      <td style="color:#7C3AED; font-weight:700;">มีคำตอบเป็นอนันต์*</td>
      <td>เส้นตรง 2 เส้น <b>ทับกันสนิท</b> เป็นเส้นเดียวกัน (*กรณี 2 ตัวแปร)</td>
    </tr>
  </tbody>
</table>

<div class="example-box" style="margin-bottom:8px;">
  <div class="ex-label">ตัวอย่างที่ 4 · ใช้กฎคราเมอร์แก้ระบบสมการ 2 ตัวแปร</div>
  <p class="ex-q">จงแก้ระบบสมการ {m("2x + 3y = 13")} และ {m("4x − y = 5")} โดยใช้กฎคราเมอร์</p>
  <div class="ex-sol">
    • หาตัวหาร {m("det(A) =")} {det2(2, 3, 4, "-1")} {m("= 2(−1) − 4(3) = −2 − 12 = −14")}<br>
    • หา {m("det(A<sub>1</sub>)")} (แทนหลัก 1 ด้วย {m("13, 5")}): {det2(13, 3, 5, "-1")} {m("= −13 − 15 = −28")} → {m("x =")} {frac("−28", "−14")} {m("= 2")}<br>
    • หา {m("det(A<sub>2</sub>)")} (แทนหลัก 2 ด้วย {m("13, 5")}): {det2(2, 13, 4, 5)} {m("= 10 − 52 = −42")} → {m("y =")} {frac("−42", "−14")} {m("= 3")}<br>
    <span class="ans-highlight">ตอบ x = 2, y = 3</span>
  </div>
</div>

<div class="warn-strip" style="margin-bottom:0;">
  <b>ระวังโดนหลอก</b> ก่อนตั้งเมทริกซ์ {m("A")} และ {m("B")} ต้องจัดเรียงสมการให้ <b>ตัวแปร {m("x, y, z")} เรียงตรงหลักฝั่งซ้าย</b> และ <b>ตัวเลขคงที่อยู่ฝั่งขวา</b> ก่อนเสมอ (ตัวแปรไหนหายไปให้ใส่เลข <b>0</b> แทน อย่าข้ามหลัก)
</div>
"""

# ==============================================================================
# PART 1 QUESTIONS (10 ORIGINAL PROBLEMS)
# ==============================================================================
PART1_QUESTIONS = [
    {
        "num": 1,
        "tag": "การเท่ากัน & บวก-คูณสเกลาร์",
        "body": (
            f"กำหนดเมทริกซ์ {m('A =')} {matrix2('2x', '-3', 4, 'y+1')}, "
            f"{m('B =')} {matrix2(1, 2, '-1', 3)} และ {m('C =')} {matrix2(8, 1, 2, 12)}<br>"
            f"ถ้า {m('A + 2B = C')} จงหาค่าของ {m('x + y')}"
        ),
        "short_ans": m("8"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> คูณ 2 เข้าทุกตัวใน B ได้ 2B = {matrix2(2, 4, '-2', 6)} แล้วบวกเข้ากับ A เทียบกับ C:<br>"
            f"{matrix2('2x+2', 1, 2, 'y+7')} = {matrix2(8, 1, 2, 12)}</p>"
            f"<p><b>ขั้นที่ 2:</b> เทียบตำแหน่งตัวแปรได้ 2x + 2 = 8 ⇒ x = 3 และ y + 7 = 12 ⇒ y = 5 "
            f"ดังนั้น <b>x + y = 3 + 5 = 8</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "ทรานสโพส & สมการเมทริกซ์",
        "body": (
            f"กำหนด {m('A =')} {matrix2(2, '-1', 3, 4)} และ {m('B =')} {matrix2(4, 1, '-1', 2)}<br>"
            f"ถ้าเมทริกซ์ {m('X')} สอดคล้องกับสมการ {m('2X − A<sup>t</sup> = 3B')} จงหาผลบวกของสมาชิกทั้งหมดในเมทริกซ์ {m('X')}"
        ),
        "short_ans": m("13"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> พลิกแถวเป็นหลักได้ A<sup>t</sup> = {matrix2(2, 3, '-1', 4)} และ 3B = {matrix2(12, 3, '-3', 6)}</p>"
            f"<p><b>ขั้นที่ 2:</b> ย้ายข้าง 2X = A<sup>t</sup> + 3B = {matrix2(14, 6, '-4', 10)} หาร 2 ทุกช่องได้ X = {matrix2(7, 3, '-2', 5)}<br>"
            f"ผลบวกสมาชิกทั้งหมดใน X คือ 7 + 3 + (−2) + 5 = <b>13</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "ประยุกต์การคูณเมทริกซ์",
        "body": (
            f"ร้านเบเกอรีแห่งหนึ่งมี 2 สาขา (สาขา A และสาขา B) ยอดขายขนมวันเสาร์แสดงด้วยเมทริกซ์ {m('Q')} "
            f"(แถว = สาขา A, B และหลัก = ครัวซองต์, บราวนี, ชีสเค้ก) ส่วนราคาต่อชิ้น (บาท) แสดงด้วยเมทริกซ์ {m('P')}:<br>"
            f"{m('Q =')} {mat_rect([[20, 15, 10], [12, 25, 8]])} &nbsp;และ&nbsp; {m('P =')} {mat_rect([[45], [60], [90]])}<br>"
            f"จงหาเมทริกซ์ยอดขายรวม {m('QP')} และระบุว่าสาขาใดทำรายได้มากกว่ากันอยู่กี่บาท"
        ),
        "short_ans": "สาขา B มากกว่า 60 บาท",
        "sol_html": (
            f"<p><b>เช็กมิติ:</b> Q (2×3) คูณ P (3×1) → ตัวในเท่ากัน ได้ผลคูณ QP มิติ 2×1 (คูณแบบนอน × ตั้ง):<br>"
            f"• สาขา A (แถว 1) = 20(45) + 15(60) + 10(90) = 900 + 900 + 900 = <b>2,700 บาท</b><br>"
            f"• สาขา B (แถว 2) = 12(45) + 25(60) + 8(90) = 540 + 1,500 + 720 = <b>2,760 บาท</b></p>"
            f"<p>ได้ QP = {mat_rect([['2,700'], ['2,760']])} → <b>สาขา B ทำรายได้มากกว่าสาขา A อยู่ 60 บาท</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "สมบัติไม่สลับที่ (AB ≠ BA)",
        "body": (
            f"กำหนด {m('A =')} {matrix2(1, 2, '-1', 3)} และ {m('B =')} {matrix2(2, '-1', 0, 4)}<br>"
            f"จงหาสมาชิกใน <b>แถวที่ 1 หลักที่ 2</b> ของเมทริกซ์ {m('AB − BA')}"
        ),
        "short_ans": m("6"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> คูณแบบนอน × ตั้งได้ AB = {matrix2(2, 7, '-2', 13)} และ BA = {matrix2(3, 1, '-4', 12)}</p>"
            f"<p><b>ขั้นที่ 2:</b> ลบกันได้ AB − BA = {matrix2('-1', 6, 2, 1)} → สมาชิกแถวที่ 1 หลักที่ 2 คือ <b>6</b><br>"
            f"<i>(ทริคไว: คิดเฉพาะช่อง (1,2) ของ AB คือ 1(−1)+2(4) = 7 ลบช่อง (1,2) ของ BA คือ 2(2)+(−1)(3) = 1 ได้ 7 − 1 = 6!)</i></p>"
        ),
    },
    {
        "num": 5,
        "tag": "พหุนามเมทริกซ์ (A² & I)",
        "body": (
            f"กำหนด {m('A =')} {matrix2(3, 1, '-2', 1)} และ {m('I')} คือเมทริกซ์เอกลักษณ์ขนาด {m('2 × 2')}<br>"
            f"จงหาเมทริกซ์ {m('A<sup>2</sup> − 3A + 2I')}"
        ),
        "short_ans": matrix2(0, 1, "-2", "-2"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> หา A<sup>2</sup> = A·A = {matrix2(7, 4, '-8', '-1')} (ห้ามยกกำลังสองรายตัว), "
            f"3A = {matrix2(9, 3, '-6', 3)} และ 2I = {matrix2(2, 0, 0, 2)}</p>"
            f"<p><b>ขั้นที่ 2:</b> นำมาบวกลบกันตรงตำแหน่ง: A<sup>2</sup> − 3A + 2I = <b>{matrix2(0, 1, '-2', '-2')}</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "สมการดีเทอร์มิแนนต์ 2×2",
        "body": (
            f"กำหนดเมทริกซ์ {m('A =')} {matrix2('x + 2', 3, 2, 'x − 1')}<br>"
            f"ถ้า {m('det(A) = 12')} จงหาผลบวกของค่า {m('x')} ทั้งหมดที่เป็นไปได้"
        ),
        "short_ans": m("−1"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> คูณลง − คูณขึ้น: (x + 2)(x − 1) − 6 = 12 ⇒ x<sup>2</sup> + x − 20 = 0</p>"
            f"<p><b>ขั้นที่ 2:</b> แยกตัวประกอบได้ (x + 5)(x − 4) = 0 ⇒ x = −5 หรือ 4 → ผลบวกคือ (−5) + 4 = <b>−1</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "ดีเทอร์มิแนนต์ 3×3 (กฎซาร์รัส)",
        "body": (
            f"จงหาค่าของ {m('det(M)')} เมื่อ {m('M =')} {mat3_tall([[2, '-1', 3], [1, 4, '-2'], [3, 0, 1]])}"
        ),
        "short_ans": m("−21"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> ต่อ 2 หลักแรก แล้วรวม 3 เส้นคูณลง (+): (2)(4)(1) + (−1)(−2)(3) + (3)(1)(0) = 8 + 6 + 0 = <b>14</b></p>"
            f"<p><b>ขั้นที่ 2:</b> รวม 3 เส้นคูณขึ้น (−): (3)(4)(3) + (0)(−2)(2) + (1)(1)(−1) = 36 + 0 − 1 = <b>35</b><br>"
            f"ดังนั้น det(M) = 14 − 35 = <b>−21</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "สมบัติ det (ดึงสเกลาร์ kⁿ)",
        "body": (
            f"กำหนดให้ {m('A')} และ {m('B')} เป็นเมทริกซ์มิติ {m('3 × 3')} โดยที่ {m('det(A) = 2')} และ {m('det(B) = −3')}<br>"
            f"จงหาค่าของ {m('det(2A<sup>2</sup>B<sup>t</sup>)')}"
        ),
        "short_ans": m("−96"),
        "sol_html": (
            f"<p><b>ระวังจุดพลาด</b> เมทริกซ์มิติ 3×3 ดึงเลข 2 ออกนอก det ต้องยกกำลัง 3 เป็น 2<sup>3</sup> = 8!<br>"
            f"det(2A<sup>2</sup>B<sup>t</sup>) = 2<sup>3</sup> · [det(A)]<sup>2</sup> · det(B) = 8 · (2)<sup>2</sup> · (−3) = <b>−96</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "สมบัติ det ผสม A⁻¹ (แนว A-Level)",
        "body": (
            f"กำหนดให้ {m('A')} และ {m('B')} เป็นเมทริกซ์มิติ {m('2 × 2')} โดยที่ {m('det(A) = 4')} และ {m('det(2AB<sup>−1</sup>) = 8')}<br>"
            f"จงหาค่าของ {m('det(3B<sup>t</sup>A<sup>−1</sup>)')}"
        ),
        "short_ans": frac(9, 2),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> มิติ 2×2 ดึงเลข 2 ออกเป็น 2<sup>2</sup> = 4: det(2AB<sup>−1</sup>) = 4·det(A)/det(B) = 16/det(B) = 8 ⇒ <b>det(B) = 2</b></p>"
            f"<p><b>ขั้นที่ 2:</b> det(3B<sup>t</sup>A<sup>−1</sup>) = 3<sup>2</sup> · det(B) · {frac(1, 'det(A)')} = 9 · 2 · {frac(1, 4)} = <b>{frac(9, 2)}</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "ท้าทาย A-Level · เมทริกซ์สามเหลี่ยม",
        "body": (
            f"กำหนดเมทริกซ์ {m('A =')} {mat3_tall([[2, 5, '-1'], [0, 'k', 4], [0, 0, 3]])} "
            f"และ {m('B =')} {mat3_tall([[1, 0, 0], [7, 2, 0], ['-3', 5, '-1']])}<br>"
            f"ถ้า {m('det(A<sup>t</sup>B<sup>2</sup>) = 72')} จงหาค่าของ {m('k')}"
        ),
        "short_ans": m("3"),
        "sol_html": (
            f"<p><b>ทริคเซียน:</b> A เป็นสามเหลี่ยมบน และ B เป็นสามเหลี่ยมล่าง → det คือผลคูณเส้นทแยงหลักทันที<br>"
            f"ได้ det(A) = 2·k·3 = 6k และ det(B) = 1·2·(−1) = −2</p>"
            f"<p><b>แทนในสมการ:</b> det(A<sup>t</sup>B<sup>2</sup>) = det(A)·[det(B)]<sup>2</sup> = (6k)(−2)<sup>2</sup> = 24k = 72 ⇒ <b>k = 3</b></p>"
        ),
    },
]

# ==============================================================================
# PART 2 QUESTIONS (10 ORIGINAL PROBLEMS)
# ==============================================================================
PART2_QUESTIONS = [
    {
        "num": 1,
        "tag": "เมทริกซ์เอกฐาน (det = 0)",
        "body": (
            f"กำหนดให้ {m('A =')} {matrix2('k + 1', 4, 3, 'k − 3')} เป็น <b>เมทริกซ์เอกฐาน</b> (Singular Matrix)<br>"
            f"จงหาผลบวกของค่า {m('k')} ทั้งหมดที่เป็นไปได้"
        ),
        "short_ans": m("2"),
        "sol_html": (
            f"<p><b>นิยาม:</b> เมทริกซ์เอกฐาน ⇔ det(A) = 0 → (k + 1)(k − 3) − 12 = 0 ⇒ k<sup>2</sup> − 2k − 15 = 0</p>"
            f"<p><b>แก้สมการ:</b> (k − 5)(k + 3) = 0 ⇒ k = 5 หรือ −3 → ผลบวกค่า k ทั้งหมดคือ 5 + (−3) = <b>2</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "สูตรลัดอินเวอร์ส 2×2",
        "body": (
            f"กำหนด {m('A =')} {matrix2(4, 2, 3, 2)} จงหาเมทริกซ์ผกผัน {m('A<sup>−1</sup>')}"
        ),
        "short_ans": f"{frac(1, 2)}{matrix2(2, '-2', '-3', 4)}",
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> หา det(A) = 4(2) − 3(2) = 8 − 6 = 2 ≠ 0 (มีอินเวอร์ส)</p>"
            f"<p><b>ขั้นที่ 2:</b> ใช้สูตรลัด <b>สลับทแยงหลัก (4 ↔ 2) · ติดลบทแยงรอง (2 → −2, 3 → −3) · หาร det</b>:<br>"
            f"A<sup>−1</sup> = <b>{frac(1, 2)}{matrix2(2, '-2', '-3', 4)}</b> หรือกระจายเข้าไปเป็น {matrix2(1, '-1', '-3/2', 2)} (เช็ก AA<sup>−1</sup> = I !)</p>"
        ),
    },
    {
        "num": 3,
        "tag": "สมการเมทริกซ์ AX = B",
        "body": (
            f"กำหนด {m('A =')} {matrix2(3, 2, 2, 1)} และ {m('B =')} {matrix2(5, '-1', 3, 2)}<br>"
            f"จงหาเมทริกซ์ {m('X')} ที่สอดคล้องกับสมการ {m('AX = B')}"
        ),
        "short_ans": matrix2(1, 5, 1, "-8"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> คูณ A<sup>−1</sup> ทางด้านซ้ายได้ X = A<sup>−1</sup>B · หา det(A) = 3 − 4 = −1 → A<sup>−1</sup> = {matrix2('-1', 2, 2, '-3')}</p>"
            f"<p><b>ขั้นที่ 2:</b> คูณ X = {matrix2('-1', 2, 2, '-3')}{matrix2(5, '-1', 3, 2)} = <b>{matrix2(1, 5, 1, '-8')}</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "สมการ XA = B (ห้ามสลับฝั่ง)",
        "body": (
            f"กำหนด {m('A<sup>−1</sup> =')} {matrix2(2, '-1', 1, 3)} และ {m('B =')} {matrix2(1, 3, 2, '-1')}<br>"
            f"ถ้า {m('XA = B')} จงหาผลบวกของสมาชิกทั้งหมดในเมทริกซ์ {m('X')}"
        ),
        "short_ans": m("11"),
        "sol_html": (
            f"<p><b>ระวังโดนหลอก</b> A อยู่ด้านขวาของ X ต้องคูณ A<sup>−1</sup> ทาง <b>ด้านขวา</b> ได้ <b>X = BA<sup>−1</sup></b> (ห้ามสลับฝั่ง)</p>"
            f"<p><b>ขั้นที่ 2:</b> X = {matrix2(1, 3, 2, '-1')}{matrix2(2, '-1', 1, 3)} = {matrix2(5, 8, 3, '-5')} "
            f"→ ผลบวกสมาชิกทั้งหมดคือ 5 + 8 + 3 + (−5) = <b>11</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "ไมเนอร์ & โคแฟกเตอร์ 3×3",
        "body": (
            f"กำหนดเมทริกซ์ {m('A =')} {mat3_tall([[1, '-2', 3], [4, 0, '-1'], [2, 5, 1]])}<br>"
            f"จงหาค่าของ {m('2C<sub>23</sub> − C<sub>12</sub>')} (เมื่อ {m('C<sub>ij</sub>')} คือโคแฟกเตอร์ของสมาชิกแถว {m('i')} หลัก {m('j')})"
        ),
        "short_ans": m("−12"),
        "sol_html": (
            f"<p><b>หา C<sub>23</sub>:</b> ตัดแถว 2 หลัก 3 ได้ M<sub>23</sub> = 1(5) − 2(−2) = 9 → C<sub>23</sub> = (−1)<sup>2+3</sup>(9) = <b>−9</b></p>"
            f"<p><b>หา C<sub>12</sub>:</b> ตัดแถว 1 หลัก 2 ได้ M<sub>12</sub> = 4(1) − 2(−1) = 6 → C<sub>12</sub> = (−1)<sup>1+2</sup>(6) = <b>−6</b><br>"
            f"แทนค่า: 2C<sub>23</sub> − C<sub>12</sub> = 2(−9) − (−6) = −18 + 6 = <b>−12</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "adj(A) & สมาชิกของ A⁻¹ (3×3)",
        "body": (
            f"กำหนดเมทริกซ์ {m('A =')} {mat3_tall([[1, 2, 0], [0, 1, 3], [2, '-1', 1]])}<br>"
            f"จงหาสมาชิกใน <b>แถวที่ 2 หลักที่ 3</b> ของเมทริกซ์ {m('A<sup>−1</sup>')}"
        ),
        "short_ans": f"−{frac(3, 16)}",
        "sol_html": (
            f"<p><b>ทริค (ไม่ต้องหาทั้ง 9 ช่อง):</b> จาก A<sup>−1</sup> = [C<sub>ij</sub>]<sup>t</sup>/det(A) → สมาชิก (2,3) คือ <b>C<sub>32</sub> / det(A)</b> (สลับเลขห้อยเพราะทรานสโพส)</p>"
            f"<p><b>คำนวณ:</b> det(A) = (1 + 12 + 0) − (0 − 3 + 0) = <b>16</b> และ M<sub>32</sub> = 1(3) − 0 = 3 ⇒ C<sub>32</sub> = (−1)<sup>5</sup>(3) = <b>−3</b><br>"
            f"ดังนั้น (A<sup>−1</sup>)<sub>23</sub> = <b>−{frac(3, 16)}</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "กฎคราเมอร์ 2 ตัวแปร (โจทย์ปัญหา)",
        "body": (
            f"ร้านกีฬาขายลูกแบดมินตันหลอดละ {m('x')} บาท และไม้แบดมินตันอันละ {m('y')} บาท<br>"
            f"• น้องมินต์ซื้อลูกแบด 3 หลอด และไม้แบด 2 อัน จ่ายเงินรวม 1,450 บาท<br>"
            f"• น้องบีมซื้อลูกแบด 2 หลอด และไม้แบด 1 อัน จ่ายเงินรวม 800 บาท<br>"
            f"จงใช้ <b>กฎคราเมอร์</b> หาค่าของ {m('x')} และ {m('y')}"
        ),
        "short_ans": m("x = 150, y = 500"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> ตั้งระบบ 3x + 2y = 1450 และ 2x + y = 800 → det(A) = 3(1) − 2(2) = <b>−1</b></p>"
            f"<p><b>ขั้นที่ 2:</b> แทนคอลัมน์คำตอบลงหลัก 1: det(A<sub>1</sub>) = 1450(1) − 800(2) = −150 ⇒ <b>x = (−150)/(−1) = 150 บาท</b><br>"
            f"แทนลงหลัก 2: det(A<sub>2</sub>) = 3(800) − 2(1450) = −500 ⇒ <b>y = (−500)/(−1) = 500 บาท</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "กฎคราเมอร์ 3 ตัวแปร",
        "body": (
            f"กำหนดระบบสมการเชิงเส้น:<br>"
            f"<div class='sub-list'>"
            f"<div>{m('x + 2y − z = 2')}</div>"
            f"<div>{m('2x − y + 3z = 9')}</div>"
            f"<div>{m('3x + y + z = 8')}</div>"
            f"</div>"
            f"จงใช้ <b>กฎคราเมอร์</b> หาค่าของ {m('y')}"
        ),
        "short_ans": m("y = 2"),
        "sol_html": (
            f"<p><b>จุดเด่นคราเมอร์:</b> ถามแค่ y หาแค่ det(A) กับ det(A<sub>2</sub>) จบเลย<br>"
            f"• det(A) = (−1 + 18 − 2) − (3 + 3 + 4) = 15 − 10 = <b>5</b><br>"
            f"• แทนหลัก 2 ด้วย (2, 9, 8): det(A<sub>2</sub>) = (9 + 18 − 16) − (−27 + 24 + 4) = 11 − 1 = <b>10</b></p>"
            f"<p>ดังนั้น y = {frac('det(A<sub>2</sub>)', 'det(A)')} = {frac(10, 5)} = <b>2</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "สมบัติ det(adj A) · แนว A-Level",
        "body": (
            f"กำหนดให้ {m('A')} เป็นเมทริกซ์มิติ {m('3 × 3')} โดยที่ {m('det(A) = −2')}<br>"
            f"จงหาค่าของ {m('det(2 adj(A))')}"
        ),
        "short_ans": m("32"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> adj(A) มีมิติ 3×3 ดึงเลข 2 ออกต้องยกกำลัง 3 → det(2 adj(A)) = 2<sup>3</sup> · det(adj(A)) = 8 · det(adj(A))</p>"
            f"<p><b>ขั้นที่ 2:</b> ใช้สูตร det(adj(A)) = [det(A)]<sup>n−1</sup> = (−2)<sup>3−1</sup> = 4 → คำตอบคือ 8 × 4 = <b>32</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "ท้าทาย A-Level · วิเคราะห์ระบบสมการ",
        "body": (
            f"กำหนดระบบสมการเชิงเส้น:<br>"
            f"<div class='sub-list'>"
            f"<div>{m('2x + ky = 6')}</div>"
            f"<div>{m('(k − 1)x + 3y = 6')}</div>"
            f"</div>"
            f"จงหาค่า {m('k')} ที่ทำให้ระบบสมการนี้ <b>(ก) มีคำตอบเป็นอนันต์</b> และ <b>(ข) ไม่มีคำตอบ</b>"
        ),
        "short_ans": "(ก) k = 3, (ข) k = −2",
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> ทั้งสองกรณีต้องได้ det(A) = 0 → 2(3) − k(k − 1) = 0 ⇒ k<sup>2</sup> − k − 6 = 0 ⇒ <b>k = 3 หรือ −2</b></p>"
            f"<p><b>ขั้นที่ 2:</b> แทนเช็กทีละค่า:<br>"
            f"• <b>k = 3:</b> ได้ 2x + 3y = 6 ทั้งสองสมการ (ทับกันสนิท, det(A<sub>1</sub>)=det(A<sub>2</sub>)=0) → <b>มีคำตอบเป็นอนันต์</b><br>"
            f"• <b>k = −2:</b> ได้ x − y = 3 และ x − y = −2 (ขนานกัน, det(A<sub>1</sub>)=30≠0) → <b>ไม่มีคำตอบ</b></p>"
        ),
    },
]

SPEC = {
    "chapter_no": "08",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 8",
    "title_main": "เมทริกซ์",
    "title_accent": "(Matrices)",
    "subtitle": (
        "สรุปครบในเล่มเดียว ตั้งแต่กฎมิติการคูณเมทริกซ์ ทรานสโพส "
        "ดีเทอร์มิแนนต์พร้อม 7 สมบัติสำคัญ สูตรลัดอินเวอร์ส โคแฟกเตอร์/adj(A) ไปจนถึงกฎคราเมอร์แก้ระบบสมการเชิงเส้น"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "พื้นฐานเมทริกซ์ การบวก-คูณ ทรานสโพส และดีเทอร์มิแนนต์",
            "toc_desc": "กฎมิติการคูณ นอน×ตั้ง, ทรานสโพส, det 2×2 / 3×3 (กฎซาร์รัส) และ 7 สมบัติสำคัญของ det",
            "theory_pages": [
                {
                    "title": "พื้นฐานเมทริกซ์ การบวก-คูณ และทรานสโพส",
                    "toc_title": "พื้นฐานเมทริกซ์ การบวก-คูณ และทรานสโพส",
                    "toc_desc": "มิติแถว×หลัก, การเท่ากัน, กฎมิติการคูณ AB และจุดระวัง AB ≠ BA",
                    "html": PART1_THEORY_1,
                },
                {
                    "title": "ดีเทอร์มิแนนต์ (det) และ 7 สมบัติสำคัญ",
                    "toc_title": "ดีเทอร์มิแนนต์ (det) ขนาด 2×2, 3×3 และ 7 สมบัติสำคัญ",
                    "toc_desc": "สูตรคูณลง−คูณขึ้น (กฎซาร์รัส), det(AB), det(kA) = kⁿdet(A), เมทริกซ์สามเหลี่ยม",
                    "html": PART1_THEORY_2,
                },
            ],
            "questions": PART1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "อินเวอร์สเมทริกซ์ (A⁻¹), โคแฟกเตอร์/adj(A) และกฎคราเมอร์",
            "toc_desc": "เมทริกซ์เอกฐาน, สูตรลัด A⁻¹ ขนาด 2×2, ไมเนอร์-โคแฟกเตอร์-adj(A) และระบบสมการเชิงเส้น",
            "theory_pages": [
                {
                    "title": "อินเวอร์สเมทริกซ์ (A⁻¹), โคแฟกเตอร์ และ adj(A)",
                    "toc_title": "อินเวอร์สเมทริกซ์ (A⁻¹), โคแฟกเตอร์ และ adj(A)",
                    "toc_desc": "เอกฐาน vs ไม่เอกฐาน, สูตรลัด 2×2 (สลับหลัก-ติดลบรอง), สมบัติ (AB)⁻¹ และ det(adj A)",
                    "html": PART2_THEORY_1,
                },
                {
                    "title": "ระบบสมการเชิงเส้น (AX = B) และกฎคราเมอร์",
                    "toc_title": "ระบบสมการเชิงเส้น (AX = B) และกฎคราเมอร์ (Cramer's Rule)",
                    "toc_desc": "วิธีแก้ด้วย X = A⁻¹B, สูตรกฎคราเมอร์ และวิเคราะห์กรณี det(A) = 0",
                    "html": PART2_THEORY_2,
                },
            ],
            "questions": PART2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


def main():
    verify_all_answers()
    # Quick safety check: ensure forbidden phrase never appears
    raw_text = str(SPEC)
    assert "ฉบับปรับปรุงใหม่" not in raw_text, "Forbidden phrase found!"
    build_handout_pdf(SPEC, OUTPUT_PDF)


if __name__ == "__main__":
    main()
