"""Small typesetting helpers shared by the five exact constructions."""

from dataclasses import dataclass

import sympy as sp

s, x, t = sp.symbols("s x t", real=True)


def tex(expr):
    return sp.latex(expr, mat_delim="(", mat_str="matrix")


@dataclass(frozen=True)
class Item:
    topic: str
    labels: tuple
    question: str
    proof: str


def item(setup, topic, labels, question, proof):
    return Item(topic, tuple(labels.split()), setup + "\n\n(a) " + question, proof)
