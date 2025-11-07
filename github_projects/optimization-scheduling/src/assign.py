from pulp import LpProblem, LpMinimize, LpVariable, lpSum, LpStatus, value

cost = [[9,2,7],[6,4,3],[5,8,1]]
n = len(cost)
prob = LpProblem('assign', LpMinimize)
x = [[LpVariable(f'x_{i}_{j}', cat='Binary') for j in range(n)] for i in range(n)]
for i in range(n):
    prob += lpSum(x[i][j] for j in range(n)) == 1
for j in range(n):
    prob += lpSum(x[i][j] for i in range(n)) == 1
prob += lpSum(cost[i][j]*x[i][j] for i in range(n) for j in range(n))
prob.solve()
for i in range(n):
    for j in range(n):
        if value(x[i][j])>0.5:
            print(i,'->',j)
