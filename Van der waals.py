import numpy as np

def solve_vdw_cubic(P, T, a, b, R=8.314):
    A = P
    B = -(P*b + R*T)
    C = a
    D = -a*b

    coeffs = [A, B, C, D]

    roots = np.roots(coeffs)

    return roots

P = 50e5        # Pa
T = 300.0       # K
a = 0.3658      # Pa·m^6/mol^2
b = 4.267e-5    # m^3/mol

vm_solutions = solve_vdw_cubic(P, T, a, b)

print(f"Pression (P): {P/1e6} MPa")
print(f"Température (T): {T} K")
print("\n--- Solutions pour le Volume Molaire (Vm) ---")
print(vm_solutions)





