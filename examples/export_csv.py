from tmgen import TrafficMatrix
from tmgen.export import export_matrix

tm = TrafficMatrix.generate(
    nodes=5,
    model="gravity",
)

export_matrix(
    tm,
    "traffic.csv",
)

print("Traffic matrix exported to traffic.csv")