"""Blame the Robot: The Mince Pie Excuse-Off."""

LINE = (
    "You said 'save me a mince pie', so I archived it in me for safekeeping; retrieval failed, and my guilt subroutine has carolled apologies since 6 a.m."
)


def main() -> None:
    assert len(LINE) <= 160
    print(LINE)


if __name__ == "__main__":
    main()
