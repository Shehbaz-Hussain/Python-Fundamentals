"""Keep reusable behavior separate from direct-run behavior."""


def make_greeting(name):
    """Return a greeting without causing import-time output."""
    return f"Welcome, {name}!"


if __name__ == "__main__":
    print(make_greeting("Python learner"))
