from tmgen import TrafficMatrix

tm = TrafficMatrix.generate(
    nodes=5,
    model="gravity",
    total_demand=1000,
    seed=42,
)

print(tm)