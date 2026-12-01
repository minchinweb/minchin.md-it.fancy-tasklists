import unicodedata

from invoke import task

try:
    from minchin.releaser import make_release
except ImportError:
    print("[WARN] minchin.releaser not installed.")


@task
def emoji(c, emoji=""):
    """
    Break an emoji into its components, to add to _VALID_FILLER_CHARS.

    Usage: inv emoji --emoji "🚶‍♀️"   (or run `inv emoji` and paste when prompted)
    """
    while not emoji:
        emoji = input("Paste emoji: ").strip()

    # Joiners and variation selectors are handled by the regex, so only the
    # base characters need adding to the filler list.
    skip = {"‍", "️"}
    bases = []
    for char in emoji:
        name = unicodedata.name(char, "<unnamed>")
        print(f"U+{ord(char):04X}  {char}  {name}")
        if char not in skip and char not in bases:
            bases.append(char)

    print(f"\nBase characters for _VALID_FILLER_CHARS: {''.join(bases)}")
