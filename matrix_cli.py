import numpy as np


def parse_row(prompt: str, expected_len: int):
    while True:
        row_str = input(prompt).strip()
        try:
            # split on spaces or commas
            parts = [p for p in row_str.replace(",", " ").split() if p]
            if len(parts) != expected_len:
                raise ValueError(f"Expected {expected_len} numbers, got {len(parts)}")
            return [float(x) for x in parts]
        except ValueError as e:
            print(f"Invalid row: {e}. Try again.")


def input_matrix(name="A"):
    while True:
        try:
            r = int(input(f"Enter rows for matrix {name}: ").strip())
            c = int(input(f"Enter cols for matrix {name}: ").strip())
            if r <= 0 or c <= 0:
                print("Rows/Cols must be positive integers.")
                continue
            rows = []
            print(f"Enter {r} rows with {c} numbers each (space/comma separated):")
            for i in range(r):
                rows.append(parse_row(f"  Row {i+1}: ", c))
            return np.array(rows, dtype=float)
        except ValueError:
            print("Please enter valid integers for rows/cols.")


def add(A, B):
    if A.shape != B.shape:
        raise ValueError("Addition requires matrices of the same shape.")
    return A + B


def sub(A, B):
    if A.shape != B.shape:
        raise ValueError("Subtraction requires matrices of the same shape.")
    return A - B


def mul(A, B):
    if A.shape[1] != B.shape[0]:
        raise ValueError("Multiplication requires A.cols == B.rows.")
    return A @ B


def transpose(M):
    return M.T


def determinant(M):
    if M.shape[0] != M.shape[1]:
        raise ValueError("Determinant requires a square matrix.")
    return float(np.linalg.det(M))


def print_matrix(M, name="Result"):
    print(f"\n{name} (shape {M.shape}):")
    with np.printoptions(precision=4, suppress=True):
        print(M)


def main():
    print("=== Matrix Operations Tool (CLI) ===")
    A = input_matrix("A")
    B = input_matrix("B")
    menu = """
Choose an operation:
1) A + B (Addition)
2) A - B (Subtraction)
3) A x B (Multiplication)
4) Transpose (A^T and B^T)
5) Determinant (det(A) and det(B))
0) Exit
"""
    while True:
        print(menu)
        choice = input("Enter choice: ").strip()
        try:
            if choice == "1":
                R = add(A, B)
                print_matrix(R, "A + B")
            elif choice == "2":
                R = sub(A, B)
                print_matrix(R, "A - B")
            elif choice == "3":
                R = mul(A, B)
                print_matrix(R, "A x B")
            elif choice == "4":
                print_matrix(transpose(A), "A^T")
                print_matrix(transpose(B), "B^T")
            elif choice == "5":
                try:
                    print(f"\ndet(A) = {determinant(A):.6f}")
                except ValueError as e:
                    print("A:", e)
                try:
                    print(f"det(B) = {determinant(B):.6f}")
                except ValueError as e:
                    print("B:", e)
            elif choice == "0":
                print("Bye!")
                break
            else:
                print("Invalid choice.")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()


