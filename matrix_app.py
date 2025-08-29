


import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Matrix Operations Tool", layout="wide")

st.title("🧮 Matrix Operations Tool")
st.caption("Add, subtract, multiply, transpose, and compute determinants using NumPy.")


def parse_matrix(text: str):
    """
    Parse matrix entered as lines of numbers separated by spaces or commas.
    Example:
        1 2 3
        4,5,6
    Returns: np.ndarray(dtype=float)
    """
    lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
    if not lines:
        raise ValueError("No data entered.")
    rows = []
    expected_len = None
    for idx, ln in enumerate(lines, start=1):
        parts = [p for p in ln.replace(",", " ").split() if p]
        if expected_len is None:
            expected_len = len(parts)
            if expected_len == 0:
                raise ValueError(f"Line {idx} is empty.")
        elif len(parts) != expected_len:
            raise ValueError(
                f"Inconsistent row length at line {idx}: expected {expected_len}, got {len(parts)}"
            )
        try:
            rows.append([float(x) for x in parts])
        except ValueError:
            raise ValueError(f"Non-numeric value on line {idx}.")
    return np.array(rows, dtype=float)


def df(M):
    return pd.DataFrame(M)


def add(A, B):
    if A.shape != B.shape:
        raise ValueError(f"Addition requires same shapes; got {A.shape} and {B.shape}.")
    return A + B


def sub(A, B):
    if A.shape != B.shape:
        raise ValueError(f"Subtraction requires same shapes; got {A.shape} and {B.shape}.")
    return A - B


def mul(A, B):
    if A.shape[1] != B.shape[0]:
        raise ValueError(f"Multiplication requires A.cols == B.rows; got {A.shape} @ {B.shape}.")
    return A @ B


def transpose(M):
    return M.T


def determinant(M):
    if M.shape[0] != M.shape[1]:
        raise ValueError(f"Determinant requires a square matrix; got {M.shape}.")
    return float(np.linalg.det(M))


with st.sidebar:
    st.header("Input Options")
    sample_a = "1 2 3\n4 5 6"
    sample_b = "7 8\n9 10\n11 12"
    load_samples = st.button("Load sample matrices")
    st.info("Enter matrices with rows on new lines, numbers separated by spaces or commas.")

col_a, col_b = st.columns(2, gap="large")

with col_a:
    st.subheader("Matrix A")
    a_text = st.text_area(
        "Enter Matrix A", value=(sample_a if load_samples else ""), height=150, key="A_text"
    )
with col_b:
    st.subheader("Matrix B")
    b_text = st.text_area(
        "Enter Matrix B", value=(sample_b if load_samples else ""), height=150, key="B_text"
    )

compute = st.button("Compute All")

placeholder = st.empty()

if compute:
    with placeholder.container():
        try:
            A = parse_matrix(a_text)
            B = parse_matrix(b_text)
        except ValueError as e:
            st.error(f"Input error: {e}")
            st.stop()

        st.markdown("### 📋 Shapes")
        st.write(f"A shape: **{A.shape}** | B shape: **{B.shape}**")

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("#### A")
            st.dataframe(df(A), use_container_width=True)
        with c2:
            st.markdown("#### B")
            st.dataframe(df(B), use_container_width=True)

        st.divider()
        st.markdown("### ➕ Addition (A + B)")
        try:
            st.dataframe(df(add(A, B)), use_container_width=True)
        except Exception as e:
            st.warning(str(e))

        st.markdown("### ➖ Subtraction (A - B)")
        try:
            st.dataframe(df(sub(A, B)), use_container_width=True)
        except Exception as e:
            st.warning(str(e))

        st.markdown("### ✖️ Multiplication (A × B)")
        try:
            st.dataframe(df(mul(A, B)), use_container_width=True)
        except Exception as e:
            st.warning(str(e))

        st.markdown("### 🔁 Transpose")
        t1, t2 = st.columns(2)
        with t1:
            st.markdown("**Aᵀ**")
            st.dataframe(df(transpose(A)), use_container_width=True)
        with t2:
            st.markdown("**Bᵀ**")
            st.dataframe(df(transpose(B)), use_container_width=True)

        st.markdown("### |A| and |B| (Determinant)")
        d1, d2 = st.columns(2)
        with d1:
            try:
                st.metric(label="det(A)", value=f"{determinant(A):.6f}")
            except Exception as e:
                st.warning(str(e))
        with d2:
            try:
                st.metric(label="det(B)", value=f"{determinant(B):.6f}")
            except Exception as e:
                st.warning(str(e))

st.caption("Tip: Save this page as a reusable tool for your linear algebra tasks.")



