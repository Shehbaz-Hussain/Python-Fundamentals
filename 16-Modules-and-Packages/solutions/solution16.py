"""Solution 16: Restrict names exposed by a module's wildcard import."""

__all__ = ["add", "subtract"]


def add(first, second):
    return first + second


def subtract(first, second):
    return first - second
