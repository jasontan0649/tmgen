from tmgen import TrafficMatrix

tm = TrafficMatrix.generate(
    nodes=5,
    model="lognormal",
    mean=0,
    sigma=1,
    seed=42,
)

print(tm)