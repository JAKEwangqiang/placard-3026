"""Museum placard from the year 3026.

A single sentence of museum copy explaining an ordinary
2026 household object — the charging cable — to future
archaeologists, completely straight-faced.
"""


def line():
    """Return the placard text."""
    # In 3026, the charging cable is a sacred relic. In 2026, it was under the sofa.
    # The placard keeps a straight face. The archaeologists do not.
    return (
        "Charging Cable, 2026. Ritual tether of the pocket oracle; "
        "its owner carried it everywhere, prayed to it daily, "
        "and still lost it under the sofa."
    )


def main():
    """Print the entry line."""
    print(line())


if __name__ == "__main__":
    main()
