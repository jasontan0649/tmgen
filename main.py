from tmgen import TrafficMatrix

print("Supported Models:")
print(TrafficMatrix.supported_models())

print()

tm = TrafficMatrix.generate(
    nodes=8,
    model="elephant",
    elephant_ratio=0.05,
    elephant_factor=20,
    total_demand=1000,
    seed=42,
)


print("Traffic Matrix:")
print(tm)