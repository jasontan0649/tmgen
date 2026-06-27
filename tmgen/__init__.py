"""
TMGen
======

A Python library for generating synthetic traffic matrices for network
research, Software-Defined Networking (SDN), and Traffic Engineering (TE).

Example
-------
>>> from tmgen import TrafficMatrix
>>> tm = TrafficMatrix.generate(nodes=10, model="random")
"""

from .generator import TrafficMatrix

__version__ = "0.1.0"

__all__ = [
    "TrafficMatrix",
]