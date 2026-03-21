import pulp
import matplotlib.pyplot as plt
import numpy as np

# 連立一次方程式
# y = x + 1
# y = -3 * x + 3

# オブジェクト
prob = pulp.LpProblem("p1", sense=pulp.LpMinimize)

# 変数
x = pulp.LpVariable("x", cat="Continuous")
y = pulp.LpVariable("y", cat="Continuous")

# 制約条件
prob += x - y + 1 == 0
prob += -3 * x - y + 3 == 0

# ソルバー起動
status = prob.solve()
print(f"演算結果:{pulp.LpStatus[status]}")
print(x.value())
print(y.value())

# グラフ化
a = np.linspace(-5, 5, 20)
b = a + 1
plt.plot(a, b)
b = 3 * a + 3
plt.plot(a, b)
plt.savefig("output.png")
