import csv, math

rows = list(csv.DictReader(open("mystery.csv")))
X = [float(r["x"]) for r in rows]
Y = [float(r["y"]) for r in rows]
n = len(X)

def solve(A, b):
    # Gaussian elimination with partial pivoting; A square
    m = len(b)
    M = [A[i][:] + [b[i]] for i in range(m)]
    for c in range(m):
        p = max(range(c, m), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(m):
            if r != c and M[c][c] != 0:
                f = M[r][c] / M[c][c]
                for k in range(c, m + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][m] / M[i][i] for i in range(m)]

def lstsq(basis_rows, target):
    # basis_rows: list of feature vectors (one per data point)
    k = len(basis_rows[0])
    ATA = [[sum(basis_rows[i][p] * basis_rows[i][q] for i in range(n)) for q in range(k)] for p in range(k)]
    ATy = [sum(basis_rows[i][p] * target[i] for i in range(n)) for p in range(k)]
    return solve(ATA, ATy)

def report(name, formula, pred):
    err = [p - y for p, y in zip(pred, Y)]
    rmse = math.sqrt(sum(e * e for e in err) / n)
    rel = max(abs(e) / abs(y) for e, y in zip(err, Y))
    ybar = sum(Y) / n
    ss_res = sum(e * e for e in err)
    ss_tot = sum((y - ybar) ** 2 for y in Y)
    r2 = 1 - ss_res / ss_tot
    print(f"{name}\n   formula: {formula}\n   RMSE = {rmse:.3f}   max |rel error| = {rel*100:.2f}%   R^2 = {r2:.6f}")
    for x, y, p in zip(X, Y, pred):
        print(f"      x={x:8.2f}  y={y:9.1f}  pred={p:9.2f}  diff={p-y:+8.2f}")
    print()
    return rmse

results = {}

# 1. Straight line y = a*x + b
a, b = lstsq([[x, 1.0] for x in X], Y)
results["linear"] = report("1. Straight line", f"y = {a:.4f}*x + {b:.4f}", [a*x+b for x in X]) 

# 2. Line through origin y = a*x
a, = lstsq([[x] for x in X], Y)
results["line through origin"] = report("2. Line through origin", f"y = {a:.4f}*x", [a*x for x in X])

# 3. Quadratic y = a*x^2 + b*x + c
c2, c1, c0 = lstsq([[x*x, x, 1.0] for x in X], Y)
results["quadratic"] = report("3. Quadratic", f"y = {c2:.5f}*x^2 + {c1:.4f}*x + {c0:.4f}", [c2*x*x+c1*x+c0 for x in X])

# 4. Cubic y = a*x^3 + b*x^2 + c*x + d
d3, d2, d1, d0 = lstsq([[x**3, x*x, x, 1.0] for x in X], Y)
results["cubic"] = report("4. Cubic", f"y = {d3:.6f}*x^3 + {d2:.5f}*x^2 + {d1:.4f}*x + {d0:.4f}", [d3*x**3+d2*x*x+d1*x+d0 for x in X])

# 5. Power law y = a*x^b, fitted by straight line in log-log space
la, b = lstsq([[1.0, math.log(x)] for x in X], [math.log(y) for y in Y])
A = math.exp(la)
results["power (log-log fit)"] = report("5. Power law, exponent free", f"y = {A:.4f}*x^{b:.4f}", [A*x**b for x in X])

# 6. Power law with exponent fixed at 1.5, coefficient fitted by least squares on y
a15, = lstsq([[x**1.5] for x in X], Y)
results["power x^1.5 (fixed exponent)"] = report("6. Power law, exponent fixed at 1.5", f"y = {a15:.4f}*x^1.5", [a15*x**1.5 for x in X])

# 7. Exponential y = a*exp(b*x), fitted in log space
la, b = lstsq([[1.0, x] for x in X], [math.log(y) for y in Y])
A = math.exp(la)
results["exponential (log fit)"] = report("7. Exponential", f"y = {A:.4f}*exp({b:.5f}*x)", [A*math.exp(b*x) for x in X])

# 8. Logarithmic y = a*ln(x) + b  (x > 0 for all rows)
a, b = lstsq([[math.log(x), 1.0] for x in X], Y)
results["logarithmic"] = report("8. Logarithmic", f"y = {a:.4f}*ln(x) + {b:.4f}", [a*math.log(x)+b for x in X])

# 9. Square-root-type check: y = a*x^2 (no intercept)
a, = lstsq([[x*x] for x in X], Y)
results["x^2 through origin"] = report("9. Square law through origin", f"y = {a:.5f}*x^2", [a*x*x for x in X])

# 10. y = a*x^3 (no intercept)
a, = lstsq([[x**3] for x in X], Y)
results["x^3 through origin"] = report("10. Cube law through origin", f"y = {a:.6f}*x^3", [a*x**3 for x in X])

print("SUMMARY (RMSE, lower is better)")
for k, v in sorted(results.items(), key=lambda kv: kv[1]):
    print(f"  {v:12.4f}  {k}")
