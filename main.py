#!/usr/bin/env python3
"""One Perfect Dish: Rendang Sapi (Padang).

Writes one concrete Indonesian recipe to /output/entry.txt.
Standard library only; no input files, no network.
"""

import os

RECIPE = """RENDANG SAPI \u2014 Slow-Braised Beef in Spiced Coconut Milk (Padang)

Serves 4: 800 g beef chuck, in 4 cm cubes; 600 ml coconut milk; 3 tbsp kerisik (toasted coconut); 2 lemongrass stalks, bruised; 4 kaffir lime leaves; 2 asam kandis or 1 tbsp tamarind; 1 tbsp palm sugar; salt.
Bumbu, blended smooth: 8 shallots; 5 garlic cloves; 4 dried red chillies, soaked; 3 cm each ginger, galangal and fresh turmeric; 3 candlenuts.

1. Blend the bumbu smooth, then simmer with lemongrass, lime leaves and coconut milk in a heavy pot over medium heat 10 minutes, until fragrant and the oil separates.
2. Add beef and asam kandis; bring to a gentle boil, then simmer at the barest bubble, lid ajar.
3. Cook 2 1/2-3 hours, stirring every 20 minutes, until the sauce is a dark, oily paste clinging to fork-tender beef.
4. Stir in kerisik and palm sugar; cook 10 minutes more until glossy and almost dry, then salt to taste.
Serve hot with steamed rice \u2014 tender beef, deep-brown and fragrant, sweet with heat."""


def validate(text):
    """Pre-write validation: the gate needs UTF-8 text of 1-1000 chars."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("recipe is empty")
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe must be 1-1000 chars, got %d" % len(text))
    for line in text.splitlines():
        if line != line.rstrip():
            raise ValueError("recipe line has trailing whitespace: %r" % line)
    text.encode("utf-8")  # raises if not encodable


def main():
    validate(RECIPE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Drop any stale entry first so the file we chmod is one we own:
    # a stale file left by another uid cannot be chmodded by us.
    try:
        os.unlink(path)
    except FileNotFoundError:
        pass
    except PermissionError:
        pass  # fall through to truncating open below
    data = RECIPE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Byte round-trip check: what was written must decode back exactly.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise RuntimeError("round-trip mismatch")
    if back.decode("utf-8") != RECIPE:
        raise RuntimeError("decoded text differs from recipe")
    os.chmod(path, 0o644)
    # Verify the mode stuck (umask or a stale file must not leave 0600).
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise RuntimeError("entry.txt mode is %o, expected 644" % mode)


if __name__ == "__main__":
    main()
