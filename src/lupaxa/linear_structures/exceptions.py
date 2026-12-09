"""Errors raised by a linear structure."""

from __future__ import annotations


class EmptyStructureError(Exception):
    """The structure has no elements."""


class IndexOutOfRangeError(IndexError):
    """The index does not point at an element."""


class StructureFullError(Exception):
    """A fixed-capacity structure has no free slot."""
