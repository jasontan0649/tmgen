from tmgen import TrafficMatrix

tm = TrafficMatrix.generate(
    nodes=5,
    model="elephant",
    elephant_ratio=0.1,
    elephant_factor=10,
    total_demand=1000,
    seed=42,
)

print(tm)