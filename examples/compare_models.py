from tmgen import TrafficMatrix

models = [
    "random",
    "gravity",
    "lognormal",
    "hotspot",
    "elephant",
]

for model in models:
    print("=" * 50)
    print(f"Model: {model}")

    tm = TrafficMatrix.generate(
        nodes=5,
        model=model,
        seed=42,
    )

    print(tm)
    print()