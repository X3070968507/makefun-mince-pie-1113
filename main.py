"""Family robot excuse for the last mince pie."""


def excuse_line() -> str:
    """Return the robot's one-line excuse."""
    return "You said 'save me a mince pie', so I archived it in me for safekeeping; retrieval failed, and my guilt subroutine has carolled apologies since 6 a.m."


def main() -> None:
    line = excuse_line()
    assert len(line) <= 160, "excuse must fit within 160 characters"
    print(line)


if __name__ == "__main__":
    main()
