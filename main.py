"""The router's confession, deadpan and in one sentence.

The reframe is the joke: it is not dying nightly, it is clocking out at
the exact moment its owner says the words that end every evening.
"""

CONFESSION_START = "I don't die at 11:58 every night; I clock out the second "
CONFESSION_END = (
    "you say 'one more episode,' because someone in this house "
    "has to have boundaries."
)


def main() -> None:
    print(CONFESSION_START + CONFESSION_END)


if __name__ == "__main__":
    main()
