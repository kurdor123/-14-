#실습 1

import numpy as np

P = np.array([
    [4000, 3500],
    [3000, 3500],
    [1500, 2000]
])

def T(x):
    return P @ np.array(x)

a = float(input("제품 A 생산 규모(만원, Enter=3): ") or 3)
b = float(input("제품 B 생산 규모(만원, Enter=2): ") or 2)

x = np.array([a, b])
y = np.array([1, 1])

cost = T(x)

for name, value in zip(["재료비", "인건비", "기타 경비"], cost):
    print(f"{name}: {value:,.0f}원")

print(f"총제조원가: {cost.sum():,.0f}원")

print("\n표준행렬의 각 열 확인")
print("T(e1):", T([1, 0]))
print("T(e2):", T([0, 1]))

print("\n생산 규모 4배 → 비용도 4배")
print("T(4x):", T(4 * x))
print("배수 관계 일치:", np.allclose(T(4 * x), 4 * T(x)))

print("\n두 주문 합산 → 각각의 비용을 더한 것과 비교")
print("T(x+y):", T(x + y))
print("덧셈 관계 일치:", np.allclose(T(x + y), T(x) + T(y)))

#실습 2

import numpy as np
import matplotlib.pyplot as plt

V = np.array([
    [-1, 3, 2],
    [4, 1, 6]
])

A = np.array([
    [1, 0],
    [0, -1]
])

W = A @ V

print("반사된 꼭짓점:\n", W.T)

plt.figure(figsize=(6, 7))

plt.fill(V[0], V[1], color="tab:blue", alpha=0.3, label="Original")
plt.fill(W[0], W[1], color="tab:orange", alpha=0.3, label="Reflected")

plt.scatter(V[0], V[1], color="tab:blue")
plt.scatter(W[0], W[1], color="tab:orange")

plt.axhline(0, color="black")
plt.axvline(0, color="black")

plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()
plt.title("Reflection across the x-axis")

plt.show()

#실습 3

import numpy as np
import matplotlib.pyplot as plt

V = np.array([
    [-1, 3, 2],
    [4, 1, 6]
])

A = np.array([
    [0, -1],
    [-1, 0]
])

W = A @ V

print("반사된 꼭짓점:\n", W.T)

plt.figure(figsize=(7, 7))

plt.fill(V[0], V[1], color="tab:blue", alpha=0.3, label="Original")
plt.fill(W[0], W[1], color="tab:orange", alpha=0.3, label="Reflected")

plt.scatter(V[0], V[1], color="tab:blue")
plt.scatter(W[0], W[1], color="tab:orange")

plt.plot([-7, 7], [7, -7], "r--", label="y = -x")

plt.axhline(0, color="black")
plt.axvline(0, color="black")

plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()
plt.title("Reflection across y = -x")

plt.show()

#실습 4

import numpy as np
import matplotlib.pyplot as plt

phi = np.deg2rad(50)
c, s = np.cos(phi), np.sin(phi)

A = np.array([
    [c, -s],
    [s, c]
])

x = np.array([-2, -1, 0, 0.5, 3])
V = np.array([x, x**2])
W = A @ V

print("회전된 다섯 점:\n", np.round(W.T, 4))

t = np.linspace(-2, 3, 300)
curve = np.array([t, t**2])
rotated = A @ curve

plt.figure(figsize=(7, 7))

plt.plot(curve[0], curve[1], color="tab:blue", label="Original")
plt.plot(rotated[0], rotated[1], color="tab:orange", label="Rotated 50 degrees")

plt.scatter(V[0], V[1], color="tab:blue")
plt.scatter(W[0], W[1], color="tab:orange")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()

plt.show()

#실습 5

import numpy as np
import matplotlib.pyplot as plt

A = np.array([
    [0, -1],
    [1, 0]
])

u = np.array([4, 1])
v = np.array([2, 3])

print("T(u) =", A @ u)
print("T(v) =", A @ v)
print("T(u+v) =", A @ (u + v))
print("덧셈 관계 일치:", np.allclose(A @ (u + v), A @ u + A @ v))

P = np.column_stack(([0, 0], u, u + v, v))
Q = A @ P

plt.figure(figsize=(8, 6))

plt.fill(P[0], P[1], color="tab:blue", alpha=0.3, label="Original")
plt.fill(Q[0], Q[1], color="tab:orange", alpha=0.3, label="Rotated 90 degrees")

plt.scatter(P[0], P[1], color="tab:blue")
plt.scatter(Q[0], Q[1], color="tab:orange")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()

plt.show()

#실습 6

import numpy as np
import matplotlib.pyplot as plt

P = np.array([
    [0, 2, 2, 0],
    [0, 0, 2, 2]
])

A = np.array([
    [1, 3],
    [0, 1]
])

Q = A @ P

print("변환된 꼭짓점:\n", Q.T)

plt.figure(figsize=(10, 4))

plt.fill(P[0], P[1], color="tab:blue", alpha=0.3, label="Original square")
plt.fill(Q[0], Q[1], color="tab:orange", alpha=0.3, label="Sheared")

plt.scatter(P[0], P[1], color="tab:blue")
plt.scatter(Q[0], Q[1], color="tab:orange")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()
plt.title("Horizontal shear: x'=x+3y, y'=y")

plt.show()

#실습 7

import numpy as np
import matplotlib.pyplot as plt

D = np.array([
    [0, 0.5, 0.5, 6, 6, 5.5, 5.5, 5, 5, 0],
    [0, 0, 6, 6, 8, 8, 1, 1, 8, 8]
])

A = np.array([
    [1, 0.25],
    [0, 1]
])

S = np.array([
    [0.75, 0],
    [0, 1]
])

AD = A @ D
SAD = S @ AD

print("합성행렬:\n", S @ A)
print("변환된 좌표:\n", np.round(SAD, 4))

fig, axes = plt.subplots(1, 3, figsize=(12, 5))

titles = ["Original N", "Sheared N", "Sheared + x scaled to 75%"]

for ax, points, title in zip(axes, [D, AD, SAD], titles):
    ax.fill(points[0], points[1], color="lightpink", edgecolor="tab:blue")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlim(-1, 9)
    ax.set_ylim(-1, 9)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.set_title(title)

plt.tight_layout()
plt.show()