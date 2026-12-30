"""The journal's words against the Brown corpus (open time, entry 032, 2026-12-30).

Counts words in entries/*.md and compares rates per 1,000 words with
five genres of the Brown corpus (American English, 1961), via NLTK:
    pip install nltk
    python3 -c "import nltk, nltk.pathsec as p; p.ALLOW_PROXIED_FETCH=True; nltk.download('brown')"
    python3 entries/032-words.py
Brown is not committed; NLTK downloads it. Entry 032 itself is left
out (it quotes "we" a dozen times); its numbers are for 001-031.
"""
import collections, glob, os, re
from nltk.corpus import brown

HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = ["one", "will", "we", "i", "think", "checked", "remembered"]
GENRES = ["belles_lettres", "learned", "lore", "news", "fiction"]


def words(text):
    return re.findall(r"[a-z']+", text.lower())


def rate(ws, k):
    return 1000 * ws.count(k) / len(ws)


if __name__ == "__main__":
    j = words(" ".join(open(f).read() for f in sorted(glob.glob(os.path.join(HERE, "*.md")))
                    if not os.path.basename(f).startswith("032")))
    print(f"journal: {len(j)} words, {len(set(j))} distinct")
    print(f"{'':16}" + "".join(f"{k:>11}" for k in WORDS))
    print(f"{'journal':16}" + "".join(f"{rate(j, k):11.2f}" for k in WORDS))
    for g in GENRES:
        b = [w.lower() for w in brown.words(categories=g) if re.fullmatch(r"[a-zA-Z']+", w)]
        print(f"{g:16}" + "".join(f"{rate(b, k):11.2f}" for k in WORDS))
