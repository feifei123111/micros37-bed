"""The bed explains itself, in its own voice, in one line.

Rejected pleas:
 * Stay. The floor is cold, your socks are missing, and I have
   arranged the blanket into a legally binding hug with a
   five-minute renewal clause.
 * No. You warmed me up for eight hours and leaving now would make
   us both look like quitters.
 * Your alarm has been snoozed four times; at this point I am not
   furniture, I am your longest relationship.
 * The pillow filed for custody of your head and, honestly, its
   case is strong.
 * Monday is outside that door. In here it is still Sunday and
   the duvet has diplomatic immunity.

The winner adds the cat, the eight hours, and a refusal to be the
only one who committed.
"""

from os import makedirs

EXCUSE = (
    "Absolutely not: you took 8 hours to reach this exact temperature, "
    "the cat is asleep on your feet, and I refuse to be the only one "
    "who committed to this morning."
)


assert len(EXCUSE) <= 280, "the bed gets at most 280 characters"


def speak() -> None:
    makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(EXCUSE)


if __name__ == "__main__":
    speak()
