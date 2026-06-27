# TMGen

> **TMGen** (Traffic Matrix Generator) is an open-source Python library for generating synthetic traffic matrices for networking research.

TMGen aims to provide a unified and lightweight interface for generating synthetic traffic matrices using commonly adopted traffic models in the networking literature. The project is designed to simplify simulation workflows for researchers, students, and practitioners working in areas such as Software-Defined Networking (SDN), Traffic Engineering (TE), Network Optimization, and Network Simulation.

> **Project Status**
>
> TMGen is currently under active early-stage development (v0.1.x). The current release provides the core generation framework and several commonly used traffic generation models. Additional models, dataset support, visualization utilities, and documentation will continue to be added in future releases.

---

# Features

Current features include:

* Unified API for traffic matrix generation
* Random traffic model
* Gravity traffic model
* Log-normal traffic model
* Hotspot traffic model
* Elephant flow traffic model
* Export utilities

  * CSV
  * Excel (.xlsx)
  * JSON
  * NumPy (.npy)
* Unit tests
* Example programs

---

# Installation

Clone the repository

```bash
git clone https://github.com/jasontan0649/tmgen.git
```

Install the package

```bash
pip install -e .
```

or install the dependencies

```bash
pip install -r requirements.txt
```

---

# Quick Start

```python
from tmgen import TrafficMatrix

tm = TrafficMatrix.generate(
    nodes=10,
    model="gravity",
    total_demand=1000,
    seed=42,
)

print(tm)
```

---

# Supported Traffic Models

| Model      | Description                                               |
| ---------- | --------------------------------------------------------- |
| Random     | Uniformly distributed traffic demands                     |
| Gravity    | Traffic proportional to origin and destination weights    |
| Log-normal | Heavy-tailed traffic demand distribution                  |
| Hotspot    | One node carries significantly higher traffic             |
| Elephant   | Small number of high-volume flows among many normal flows |

---

# Exporting Traffic Matrices

```python
from tmgen.export import export_matrix

export_matrix(
    matrix,
    "traffic.csv",
)
```

Supported formats:

* CSV
* Excel (.xlsx)
* JSON
* NumPy (.npy)

---

# Project Structure

```
tmgen/
│
├── tmgen/
│   ├── generator.py
│   ├── random.py
│   ├── gravity.py
│   ├── lognormal.py
│   ├── hotspot.py
│   ├── elephant.py
│   ├── export.py
│   ├── utils.py
│   └── exceptions.py
│
├── examples/
├── tests/
├── README.md
├── LICENSE
└── pyproject.toml
```

---

# Roadmap

Planned future developments include:

* Additional traffic generation models
* Time-varying traffic matrix generation
* Dataset import utilities
* Additional export formats
* Visualization utilities
* Improved documentation
* PyPI release

---

# Contributing

Contributions, bug reports, feature requests, and suggestions are welcome.

If you encounter an issue or have an idea for improvement, please open an issue or submit a pull request.

---

# License

This project is released under the MIT License.

---

# Acknowledgements

TMGen is developed as an open-source project to support networking research and education. The goal is not to introduce new traffic generation algorithms, but to provide a consistent, reusable, and extensible Python toolkit that simplifies the use of commonly adopted traffic models in network simulation and experimentation.
