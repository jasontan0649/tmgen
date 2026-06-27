from tmgen import TrafficMatrix

tm = TrafficMatrix.generate(
    nodes=5,
    model="random",
    min_demand=10,
    max_demand=100,
    seed=42,
)

print(tm)