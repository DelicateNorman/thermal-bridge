"""Construct candidate tests for the 64:1 case. Floating point only; check separately."""

import sys
import json
import numpy as np
import scipy.sparse as sp
import clarabel


def dual(N):
    n = 3 * N + 1
    area = n * n
    ind = []
    row = []
    val = []

    def entry(z, i, v):
        row.append(z)
        ind.append(i)
        val.append(v)

    def diff(z, i, j, v):
        entry(z, i, v)
        entry(z, j, -v)

    L = (n - 1) * n
    R = n - 1
    diff(0, L, R, 1)
    entry(1, R, 1)
    entry(2, area + R, 1)
    cones = [clarabel.ZeroConeT(3)]
    k = np.array([[16, 4, 1], [1, 16, 4], [4, 1, 16]], float)
    z = 3
    for i in range(n - 1):
        for j in range(n - 1):
            ratios = np.unique(k[i // N] / k[j // N]) ** 0.5
            for bit in (0, 1):
                u = i * n + j + bit
                v = i * n + j + n * bit
                for r in ratios:
                    diff(z, u + n, u, 1)
                    diff(z, area + v + 1, area + v, 1)
                    diff(z + 1, u + n, u, 1)
                    diff(z + 1, area + v + 1, area + v, -1)
                    diff(z + 2, v + 1, v, r)
                    diff(z + 2, area + u + n, area + u, 1 / r)
                    cones.append(clarabel.SecondOrderConeT(3))
                    z += 3
    opts = clarabel.DefaultSettings()
    opts.verbose = False
    opts.max_iter = 120
    opts.max_threads = 2
    opts.direct_solve_method = "qdldl"
    rhs = np.zeros(z)
    rhs[0] = 1
    obj = np.zeros(2 * area)
    obj[area + L] = 1
    obj[area + R] = -1
    sol = clarabel.DefaultSolver(
        sp.csc_matrix((2 * area, 2 * area)),
        obj,
        sp.csc_matrix((val, (row, ind)), shape=(z, 2 * area)),
        rhs,
        cones,
        opts,
    ).solve()
    print("grid", N, "status", sol.status, "bound estimate", sol.obj_val, flush=True)
    fields = np.array(sol.x).reshape(2, n, n)
    # Shift the diagonal derivatives slightly inward before rounding.
    for i in range(n):
        fields[0, i, :] -= 1.0e-6 * i / N
        fields[1, :, i] -= 1.0e-6 * i / N
    return {"N": N, "fields": np.rint(1.0e10 * fields).astype(np.int64).tolist()}


if __name__ == "__main__":
    N = int(sys.argv[1])
    cert = dual(N)
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w") as file:
            json.dump(cert, file, separators=(",", ":"))
            file.write("\n")
