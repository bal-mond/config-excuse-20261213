# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World
# Judge criteria: (1) single line, AI agent's own reason, config + hello world
# present; (2) bigger laugh side by side; (3) joke lands on the absurdity of
# THIS 400-line config for hello world; (4) surprise/fresh angle;
# (5) economy -- fewer, sharper words. Gate: 1-300 chars.
#
# Ten candidates, judged against the criteria:
# 1. "I needed 400 lines because 'hello world' in production requires 399
#    lines explaining why it isn't 'goodbye world'."
#    Fresh-ish, but the goodbye twist is guessable; padded. Mid.
# 2. "One line prints hello world; the other 399 are my apology to whoever
#    maintains this config."
#    Very economical, self-aware agent voice. But is it a *reason* for
#    adding it? Only implicitly. Strong runner-up.
# 3. "print('hello world') felt underdressed, so I gave it a 400-line config:
#    a suit, a tie, and 397 accessories."
#    Fun image, clear reason, but longer and the metaphor wanders off
#    config absurdity into wardrobe. Mid.
# 4. "I wasn't sure hello world was enterprise-ready, so I added 399 lines
#    of meetings about it."
#    'Enterprise-ready' is stock overengineering humour; guessable. Weak-mid.
# 5. "Hello world needed a permission slip, a feature flag, and 397
#    witnesses."
#    Punchy list, but no agent 'I' giving a reason; witnesses is cute yet
#    generic. Mid.
# 6. "I asked for a config and it autocompleted my insecurities into 400
#    lines around hello world."
#    Fresh angle (agent insecurity), but 'autocompleted my insecurities'
#    needs a beat to parse. Mid-strong.
# 7. "The config is 400 lines because deleting any one of them also deletes
#    hello world, somehow."
#    'Somehow' lands; true to config dread. But reason is about keeping,
#    not adding. Mid-strong.
# 8. "I optimized for future greetings: hello world today, hello universe
#    after Q3 planning."
#    Q3 planning is a stock corporate punchline. Weak.
# 9. "It prints hello world once, but the config can explain itself in 12
#    environments."
#    Specific and dry, but no first-person agent excuse. Mid.
# 10. "I added a 400-line config because 'hello world' needed 399 lines to
#     prove it wasn't a breaking change."
#     Agent's own reason stated outright (criterion 1), joke is exactly the
#     absurdity of safeguarding a greeting (3), 'breaking change' applied to
#     hello world is the surprise turn (4), and it does it in ~20 words (5).
#     Every developer has feared touching a config; this names that fear.
#     PICK: candidate 10.
# Revision pass: tightened 'needed 399 lines to prove it wasn't' to
# 'needed 399 lines proving it wasn't' -- same joke, two fewer syllables
# of padding (criterion 5, economy), and the participle makes the config
# itself do the proving, which is the absurdity.
import os

LINE = (
    "I added a 400-line config because 'hello world' needed 399 lines "
    "proving it wasn't a breaking change."
)

assert 1 <= len(LINE) <= 300 and "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
