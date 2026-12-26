"""Integer test for the upper bound and exact rational bridge. No solver needed."""

from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path
import json
import sys
import copy

k = {"A": (16, 1, 4), "B": (4, 16, 1), "C": (1, 4, 16)}
factor = {"A": 1, "B": 4, "C": 16}


def primitive(law, t):
    return sum(x * min(1, max(0, t - i)) for i, x in enumerate(k[law]))


def bridge():
    temps = {
        "H": (3, 0),
        "P": (Q(21, 17), 2),
        "Q": (Q(8, 11), Q(23, 11)),
        "J": (Q(749, 284), 1),
        "D": (0, 3),
    }
    edges = [
        ("H", "P", "C", Q(1, 5)),
        ("P", "D", "B", Q(4049, 9425)),
        ("P", "Q", "C", Q(3696, 9425)),
        ("H", "J", "C", Q(913628, 1762475)),
        ("J", "Q", "A", Q(913628, 2403375)),
        ("Q", "D", "A", Q(95947, 320450)),
    ]
    return temps, edges


def check_bridge(temps, edges):
    flows = []
    for r in (0, 1):
        balance = defaultdict(int)
        for i, j, law, w in edges:
            assert 0 < w / factor[law] < 1
            cur = w * (primitive(law, temps[i][r]) - primitive(law, temps[j][r]))
            balance[i] += cur
            balance[j] -= cur
        assert all(balance[i] == 0 for i in ("P", "Q", "J"))
        assert balance["H"] == -balance["D"]
        flows.append((-1) ** r * balance["H"])
    assert flows[1] > 0 and flows[0] / flows[1] == Q(12019756, 2676103)
    return flows


def network(data):
    assert set(data) == {"nodes", "rods"}
    T = {}
    for v, pair in data["nodes"].items():
        assert isinstance(v, str) and isinstance(pair, list) and len(pair) == 2
        assert all(type(x) is str for x in pair)
        T[v] = tuple(map(Q, pair))
        assert all(0 <= t <= 3 for t in T[v])
    assert T["H"] == (3, 0) and T["D"] == (0, 3)
    adj = {v: set() for v in T}
    net = {v: [Q(0), Q(0)] for v in T}
    for a, b, material, weight in data["rods"]:
        assert a != b and material in k and type(weight) is str
        adj[a].add(b)
        adj[b].add(a)
        w = Q(weight)
        assert w > 0
        for r in (0, 1):
            f = w * (primitive(material, T[a][r]) - primitive(material, T[b][r]))
            net[a][r] += f
            net[b][r] -= f
    reached = {"H"}
    todo = ["H"]
    while todo:
        new = adj[todo.pop()] - reached
        reached.update(new)
        todo.extend(new)
    assert reached == set(T)
    assert all(net[v] == [0, 0] for v in reached - {"H", "D"})
    assert net["H"] == [-a for a in net["D"]]
    assert net["H"][0] > 0 > net["H"][1]
    return -net["H"][0] / net["H"][1]


def check_upper(cert):
    n = cert["N"]
    F, G = cert["fields"]
    assert type(n) is int and n >= 1
    N = 3 * n
    for field in (F, G):
        assert len(field) == N + 1
        for a in field:
            assert len(a) == N + 1 and all(type(x) is int for x in a)
    dF = F[N][0] - F[0][N]
    dG = G[N][0] - G[0][N]
    assert dF > 0 and dG > 0
    minimum = None
    for i in range(N):
        for j in range(N):
            for b in [0, 1]:
                fu = F[i + 1][j + b] - F[i][j + b]
                gu = G[i + 1][j + b] - G[i][j + b]
                fv = F[i + b][j + 1] - F[i + b][j]
                gv = G[i + b][j + 1] - G[i + b][j]
                assert fu <= 0 and gv <= 0
                for row in k.values():
                    p, q = row[i // n], row[j // n]
                    t = 4 * fu * gv * p * q - (p * fv + q * gu) ** 2
                    assert t >= 0, (i, j, b, p, q, t)
                    minimum = t if minimum is None else min(t, minimum)
    return Q(dG, dF), minimum, 6 * N * N


def reject(action):
    try:
        action()
    except AssertionError:
        return
    raise AssertionError("altered data passed")


def run():
    bilayer = {"nodes":{"H":["3","0"], "D":["0","3"], "V":["1","2"]},
               "rods":[["H","V","C","4"],["V","D","A","5"]]}
    assert network(bilayer) == 4
    # For all three column integrals of the fastest-ratio envelope.
    M = [[max(Q(row[i],row[j]) for row in k.values()) for j in range(3)]
         for i in range(3)]
    assert M == [[1,16,4],[4,1,16],[16,4,1]]
    assert M[2][0]/4 == M[2][1]*3/4+M[1][1] == M[0][2] == 4
    for u,v,a,b in [("A","B",1,1),("A","C",1,64),("B","C",1,1)]:
        bands = [(Q(factor[u]*x,a), Q(factor[v]*y,b)) for x,y in zip(k[u],k[v])]
        assert sum(map(max,bands)) == 4*sum(map(min,bands))
    print("bilayer, three pair bounds and series-parallel breakpoints: 4")
    data = json.loads(Path("network.json").read_text())
    R = network(data)
    assert R == Q(143066860276497990978059928494902, 31770988916401966854419269808155)
    print("16 rods:", R, float(R))
    for invalid in (
        lambda d: d["rods"].pop(),
        lambda d: d["nodes"].update(H=["0","3"]),
        lambda d: d["nodes"].update(R2=["1","2"]),
        lambda d: d["rods"][0].__setitem__(3, "-1"),
        lambda d: d["nodes"].update(extra=["1","1"]),
        lambda d: d["rods"][1].__setitem__(2, "B"),
    ):
        bad = copy.deepcopy(data)
        invalid(bad)
        reject(lambda: network(bad))
    print("rejected 6 network mutations")
    T, E = bridge()
    f, r = check_bridge(T, E)
    print("forward", f, "reverse", r, "ratio", f / r, float(f / r))
    assert (f - Q(1, 10**6)) / (r + Q(1, 10**6)) > Q(44915, 10000)
    cert = json.loads(Path("upper.json").read_text())
    upper, slack, num = check_upper(cert)
    print("integer matrix tests", num, "minimum scaled determinant", slack)
    print("upper", upper, float(upper))
    assert upper == Q(9093294719,1999994000)
    assert Q(9,2) < R < Q(113,25) < upper < R*Q(101,100)
    reject(lambda: check_bridge(T, E[:-1]))
    reject(lambda: check_bridge(dict(T, P=(Q(21, 17), Q(199, 100))), E))
    reject(lambda: check_upper(dict(cert, fields=cert["fields"][::-1])))
    cert["fields"][0][1][0] = cert["fields"][0][0][0] + 1
    reject(lambda: check_upper(cert))
    print(
        "PASS: dropped rod, displaced node, exchanged fields and positive derivative rejected"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    if len(sys.argv) == 1:
        run()
    else:
        mode, path = sys.argv[1:]
        cert = json.loads(Path(path).read_text())
        if mode == "lower":
            r = network(cert)
            print("verified ratio", r, "strictly exceeds 113/25:", r > Q(113,25))
        elif mode == "upper":
            u, slack, count = check_upper(cert)
            print("verified upper", u, "at most 113/25:", u <= Q(113,25))
        else:
            raise ValueError("expected lower or upper")
