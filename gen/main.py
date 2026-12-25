"""Prints documents and queries with the results that they must have.

A line is `+ NAME WEIGHT TEXT ...` for a document, with `_` between words,
`- NAME` for one that is taken out, or `? QUERY` with the names and scores of
all hits. The scores come from the formula here, which goes through every text
word by word. A name can come again, and then the document is a new one.
"""

import math
import random

random.seed(8)
WORDS = "alpha alp beta better bet gamma gam delta one two Città città ONE perché x1".split()
docs = {}


def words(text):
    return [w.lower().replace("à", "a").replace("é", "e") for w in text.split("_") if w]


def places(texts, parts, start):
    """Returns the weights of all places where the parts are in a row."""
    out = []
    for weight, text in texts:
        have = words(text)
        for at in range(len(have) - len(parts) + 1):
            here = have[at:at + len(parts)]
            if here[:-1] == parts[:-1] and (here[-1].startswith(parts[-1]) if start else here[-1] == parts[-1]):
                out.append(weight)
    return out


def rarity(parts, start):
    total = 0
    for at, part in enumerate(parts):
        begins = start and at == len(parts) - 1
        have = sum(1 for texts in docs.values() if places(texts, [part], begins))
        total += math.log(1 + (len(docs) - have + 0.5) / (have + 0.5))
    return total


def search(clauses):
    lengths = {name: sum(w * len(words(t)) for w, t in texts) for name, texts in docs.items()}
    average = sum(lengths.values()) / len(docs) if docs else 1
    scores = {}
    for order, (name, texts) in enumerate(docs.items()):
        score, fits = 0, True
        for need, parts, start in clauses:
            weight = sum(places(texts, parts, start))
            if need == "-":
                fits = fits and not weight
                continue
            if need == "+":
                fits = fits and weight > 0
            if weight:
                score += rarity(parts, start) * weight * 2.2 / (weight + 1.2 * (0.25 + 0.75 * lengths[name] / average))
        if fits and score:
            scores[name] = score
    return sorted(scores.items(), key=lambda hit: -hit[1])


for step in range(1500):
    kind = random.random()
    if kind < 0.3:
        name = "d%d" % random.randrange(40)
        docs.pop(name, None)
        docs[name] = [(weight, "_".join(random.choice(WORDS) for _ in range(random.randint(0, 9))))
                      for weight in random.choice([[1], [3, 1], [5, 2, 1]])]
        print("+", name, *[f"{w} {t}" for w, t in docs[name]])
    elif kind < 0.4 and docs:
        name = random.choice(list(docs))
        del docs[name]
        print("-", name)
    else:
        clauses, written = [], []
        for _ in range(random.randint(1, 3)):
            need = random.choice(["", "", "", "+", "-"])
            parts = [random.choice(WORDS) for _ in range(random.choice([1, 1, 2, 3]))]
            start = random.random() < 0.3
            if start:
                parts[-1] = parts[-1][:random.randint(1, len(parts[-1]))]
            quoted = len(parts) > 1
            written.append(need + ('"' if quoted else "") + "_".join(parts) + ('"' if quoted else "") + "*" * start)
            clauses.append((need, words("_".join(parts)), start))
        print("?", "~".join(written), *[f"{name} {score:.9f}" for name, score in search(clauses)])
