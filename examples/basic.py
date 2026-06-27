from tmgen import TrafficMatrix

tm = TrafficMatrix.generate(
    nodes=10,
    model="gravity",
    total_demand=1000,
)

print(tm)