"""Lesson 30 (Advanced Math): addition of vectors, overlapping triangles. Every
source is reachable from in-range parameters and checks with the deck's answer;
the proof checker accepts the deck's rows (30.6 in the deck's own order) and
rejects broken proofs; wrong vectors fail; every type draws, checks, and keeps
its shape; the combos table is remade; edits solve again.

    python3 tests/test_adv_lesson_30.py
"""
import random, re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sheets import library
from sheets.banks import adv_lesson_30 as B

lib = library.current()
assert "adv_lesson_30" in dict(lib.view("Advanced Math"))["Lessons"]
assert B.TITLE == "Lesson 30: Addition of Vectors, Overlapping Triangles"
assert B.type_instructions("1") == "Solve." and B.type_instructions("4") == "Write a two-column proof."

# ---- every source: the deck's answer, and checked
VECTORS = [   # (id, type, story, prompt, deck answer)
    ("ex 30.1", "1", "sum", "4/20 degree + 7/-230 degree", "6.77/96.27 degree"),
    ("ex 30.2", "2", "lb", "4/50 degree + -6/170 degree", "8.72/193.40 degree lb"),      # the deck: -8.72/13.40
    ("ex 30.3", "3", "newtons", "20/30 degree; 25/0 degree", "12.61/-52.48 degree newtons"),
    ("PS 6", "1", "polar", "7/-200 degree + 5/276 degree", "6.59/203.06 degree"),
    ("PS 7", "2", "polar", "-14/130 degree + 7/-30 degree", "20.71/136.64 degree"),
]
PROOFS = [   # (id, type, prompt, deck rows)
    ("ex 30.4", "4", "bowtie B A D C; A B = D C, B D = C A; show triangle A B D = triangle D C A",
     "A B = D C | given; B D = C A | given; A D = A D | reflexive; triangle A B D = triangle D C A | SSS"),
    ("ex 30.5", "5", "fork Q P R X Y; P Q = R Q, Q Y = Q X; show triangle P Q Y = triangle R Q X",
     "P Q = R Q | given; Q Y = Q X | given; angle Q = angle Q | reflexive; triangle P Q Y = triangle R Q X | SAS"),
    ("ex 30.6", "6", "cross Z X Y U V; X Z = Y Z, X V perp Y Z, Y U perp X Z; show X V = Y U",
     "X Z = Y Z | given; X V perp Y Z and Y U perp X Z | given; right angle Z V X and angle Z U Y | perpright; "
     "angle Z V X = angle Z U Y | allright; angle Z = angle Z | reflexive; angle V X Z = angle U Y Z | third; "
     "triangle X Z V = triangle Y Z U | AAAS; X V = Y U | CPCTC"),
    ("PS 8", "4", "bowtie P Q R S; right angle P Q R and angle S R Q, P Q = S R; show triangle P Q R = triangle S R Q",
     "right angle P Q R and angle S R Q | given; angle P Q R = angle S R Q | allright; P Q = S R | given; "
     "Q R = Q R | reflexive; triangle P Q R = triangle S R Q | SAS"),
    ("PS 9", "4", "bowtie A B C D; A B = D C, A C = D B; show triangle A B C = triangle D C B",
     "A B = D C | given; A C = D B | given; B C = B C | reflexive; triangle A B C = triangle D C B | SSS"),
]
for sid, typ, story, prompt, answer in VECTORS:
    assert B.answer_of(typ, prompt, story) == answer, (sid, B.answer_of(typ, prompt, story), answer)
    assert B.check(dict(type=typ, story=story, prompt=prompt, answer=answer)) == "checked", sid
for sid, typ, prompt, answer in PROOFS:
    assert B.kind_of(prompt) == typ, sid
    assert B.answer_of(typ, prompt) == answer, (sid, B.answer_of(typ, prompt))
    assert B.check(dict(type=typ, prompt=prompt, answer=answer)) == "checked", sid
# the deck's own forms, accepted too
DECK_FORMS = [
    ("2", "lb", "4/50 degree + -6/170 degree", "-8.72/13.40 degree lb"),            # 30.2 as the deck writes it
    ("6", None, PROOFS[2][2],                                                        # 30.6 in the deck's order
     "angle Z = angle Z | reflexive; X V perp Y Z and Y U perp X Z | given; right angle Z V X and angle Z U Y | "
     "perpright; angle Z V X = angle Z U Y | allright; angle V X Z = angle U Y Z | third; X Z = Y Z | given; "
     "triangle X Z V = triangle Y Z U | AAAS; X V = Y U | CPCTC"),
]
for typ, story, prompt, answer in DECK_FORMS:
    assert B.check(dict(type=typ, story=story, prompt=prompt, answer=answer)) == "checked", answer

# ---- every source is reachable: its template builds it from in-range parameters
REACH = {
    "ex 30.1": (B.t1, dict(story="sum", r1=4, a1=20, r2=7, a2=-230)),
    "ex 30.2": (B.t2, dict(story="lb", r1=4, a1=50, r2=-6, a2=170)),
    "ex 30.3": (B.t3, dict(story="newtons", r1=20, a1=30, r2=25, a2=0)),
    "PS 6": (B.t1, dict(story="polar", r1=7, a1=-200, r2=5, a2=276)),
    "PS 7": (B.t2, dict(story="polar", r1=-14, a1=130, r2=7, a2=-30)),
    "ex 30.4": (B.build, dict(family="bowtie", names=("B", "A", "D", "C"), givens=(2, 3), goal=1)),
    "ex 30.5": (B.build, dict(family="fork", names=("Q", "P", "R", "X", "Y"), givens=(0, 1), goal=0)),
    "ex 30.6": (B.build, dict(family="cross", names=("Z", "X", "Y", "U", "V"), givens=(0, 5, 6), goal=1)),
    "PS 8": (B.build, dict(family="bowtie", names=("P", "Q", "R", "S"), givens=(0, 1), goal=0)),
    "PS 9": (B.build, dict(family="bowtie", names=("A", "B", "C", "D"), givens=(1, 3), goal=0)),
}
prompt_of = {s[0]: s[3] for s in VECTORS} | {s[0]: s[2] for s in PROOFS}
type_of = {s[0]: s[1] for s in VECTORS} | {s[0]: s[1] for s in PROOFS}
story_of = {s[0]: s[2] for s in VECTORS}
assert set(REACH) == set(prompt_of)                                    # nothing left out
for sid, (build, params) in REACH.items():
    out = build(**params)
    prompt = out[1] if isinstance(out, tuple) else out
    assert prompt == prompt_of[sid], (sid, prompt)
    if isinstance(out, tuple):
        assert out[0] == story_of[sid], sid
    assert B.in_range(build, params), sid
    assert any(b is build for _, b in B.TEMPLATES[type_of[sid]]), sid
    if build is B.build:
        assert (tuple(params["givens"]), params["goal"]) in B.combos(type_of[sid], params["family"]), sid
assert sorted(set(type_of.values())) == B.KEYS                         # every type has a source
# out of range
assert not B.in_range(B.t1, dict(story="sum", r1=4, a1=90, r2=7, a2=-230))     # an addend on an axis
assert not B.in_range(B.t1, dict(story="sum", r1=4, a1=20, r2=-7, a2=-230))    # "+ -7/-230°"
assert not B.in_range(B.t1, dict(story="sum", r1=5, a1=20, r2=5, a2=200))      # they cancel
assert not B.in_range(B.build, dict(family="bowtie", names=("A", "B", "D", "C"), givens=(1, 3), goal=0))  # letters
assert not B.in_range(B.build, dict(family="fork", names=("Q", "P", "R", "X", "Y"), givens=(0,), goal=0))

# ---- the combos table is what enumerate_combos makes
for (k, f), v in B.COMBOS.items():
    assert B.enumerate_combos(k, f) == v, (k, f)
assert set(B.COMBOS) == {(k, f) for k in B.PROOF_TYPES for f in B.FAMILIES if B.enumerate_combos(k, f)}

# ---- wrong vectors fail
WRONG_V = [
    ("ex 30.1", "6.77/83.73 degree"),                   # the related angle, not placed in the quadrant
    ("ex 30.1", "6.77/96.3 degree"),                    # one place
    ("ex 30.1", "6.78/96.27 degree"),
    ("ex 30.1", "6.77/-263.73 degree"),                 # outside 0° to 360°
    ("ex 30.2", "8.72/193.40 degree"),                  # no unit
    ("ex 30.2", "8.72/13.40 degree lb"),                # the resultant, not the equilibrant
    ("ex 30.3", "12.61/307.52 degree newtons"),         # Type 3: -180° to 180°
    ("ex 30.3", "12.61/52.48 degree newtons"),
    ("PS 6", "6.59/23.06 degree"),
    ("PS 7", "20.71/-43.36 degree"),                    # the resultant
]
src = {s[0]: dict(type=s[1], story=s[2], prompt=s[3], answer=s[4]) for s in VECTORS}
for sid, answer in WRONG_V:
    got = B.check(dict(src[sid], answer=answer))
    assert got != "checked", (sid, answer, got)
# the exact value rounded is accepted too (30.1 exactly: 6.77/96.28)
assert B.check(dict(src["ex 30.1"], answer="6.77/96.28 degree")) == "checked"

# ---- broken proofs fail
psrc = {s[0]: dict(type=s[1], prompt=s[2], answer=s[3]) for s in PROOFS}
def drop(answer, i):
    rows = answer.split("; ")
    return "; ".join(rows[:i] + rows[i + 1:])
WRONG_P = [
    ("ex 30.4", drop(psrc["ex 30.4"]["answer"], 2)),                           # no reflexive side
    ("ex 30.4", psrc["ex 30.4"]["answer"].replace("| SSS", "| SAS")),
    ("ex 30.4", psrc["ex 30.4"]["answer"].replace("triangle D C A", "triangle D A C")),   # not corresponding
    ("ex 30.5", psrc["ex 30.5"]["answer"].replace("| SAS", "| SSS")),
    ("ex 30.5", drop(psrc["ex 30.5"]["answer"], 1)),                           # a given left out
    ("ex 30.6", drop(psrc["ex 30.6"]["answer"], 2)),                           # right angles not shown
    ("ex 30.6", drop(psrc["ex 30.6"]["answer"], 5)),                           # no third angles for AAAS
    ("ex 30.6", psrc["ex 30.6"]["answer"].replace("X V = Y U | CPCTC", "X V = Y U | given")),
    ("ex 30.6", psrc["ex 30.6"]["answer"].replace("angle Z = angle Z | reflexive", "angle Z V X = angle Z V X | reflexive")),
    ("PS 8", drop(psrc["PS 8"]["answer"], 1)),                                 # all right angles congruent, left out
    ("PS 8", psrc["PS 8"]["answer"].replace("| allright", "| given")),
    ("PS 9", psrc["PS 9"]["answer"].replace("B C = B C | reflexive", "A D = A D | reflexive")),
]
for sid, answer in WRONG_P:
    got = B.check(dict(psrc[sid], answer=answer))
    assert got != "checked", (sid, answer, got)

# ---- every type: drawn, checked, and in its shape
VSHAPE = r"^-?\d+/-?\d+ degree( \+ -?\d+/-?\d+ degree|; \d+/-?\d+ degree)$"
rng = random.Random(30)
families = {k: set() for k in B.PROOF_TYPES}
for k in B.KEYS:
    seen = set()
    for i in range(120):
        if i % 10 == 0:
            seen = set()
        p = B.generate(k, rng, seen)
        assert B.check(p) == "checked", p
        if k in B.VECTOR_TYPES:
            assert re.search(VSHAPE, p["prompt"]), p
            assert B.answer_of(k, p["prompt"], p["story"]) == p["answer"], p
            r_, th = re.match(r"(\S+)/(\S+) degree", p["answer"]).groups()
            assert float(r_) >= 1 and (-180 < float(th) <= 180 if k == "3" else 0 <= float(th) < 360), p
            assert "+ -" not in p["prompt"] or p["story"] == "lb", p
        else:
            assert B.kind_of(p["prompt"]) == k and B.answer_of(k, p["prompt"]) == p["answer"], p
            families[k].add(p["prompt"].split()[0])
            rows = p["answer"].split("; ")
            assert rows[-1].endswith("| CPCTC") == (k == "6"), p
            assert sum(r.endswith("| reflexive") for r in rows) >= (0 if k == "6" else 1), p
assert families["4"] == {"bowtie", "cross"} and families["5"] == {"fork", "cross"}, families
assert families["6"] == {"bowtie", "fork", "cross"}, families

# ---- showing
p = dict(src["ex 30.1"], type="1")
assert B.text(p) == "Find the resultant of 4/20° + 7/−230°.", B.text(p)
assert "underline" in B.typst(p) and "underline" in B.answer_typst(p)
assert B.answer_text(dict(src["ex 30.2"])) == "8.72/193.40° lb"
p = psrc["PS 8"]
assert B.text(p).startswith("Given: ∠PQR and ∠SRQ are right angles and PQ ≅ SR."), B.text(p)
assert "rights" not in B.typst(p) and "#table" in B.answer_typst(p)
assert B.answer_text(psrc["ex 30.6"]).splitlines()[1] == "2. XV ⊥ YZ and YU ⊥ XZ   Given"

# ---- editing
p, status = B.from_edit("5/20 degree + 7/-230 degree", dict(src["ex 30.1"], source="template"))
assert status == "checked" and p["answer"] == B.answer_of("1", "5/20 degree + 7/-230 degree", "sum"), p
p, status = B.from_edit(psrc["PS 9"]["prompt"].replace("A C = D B", "angle A B C = angle D C B"), psrc["PS 9"])
assert status == "checked" and p["answer"].endswith("| SAS"), p
p, status = B.with_answer(src["ex 30.3"], "12.61/-52.48° newtons")
assert status == "checked", p
try:
    B.from_edit("bowtie A B C D; show it", psrc["PS 9"]); raise AssertionError("unreadable")
except ValueError:
    pass

print("adv_lesson_30: ok")
