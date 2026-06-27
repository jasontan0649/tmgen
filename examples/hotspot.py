from tmgen import TrafficMatrix

tm = TrafficMatrix.generate(
    nodes=5,
    model="hotspot",
    hotspot_node=2,
    hotspot_factor=8,
    total_demand=1000,
    seed=42,
)

print(tm)