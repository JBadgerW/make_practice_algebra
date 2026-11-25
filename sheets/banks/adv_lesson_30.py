"""Lesson 30 (Advanced Math): addition of vectors, overlapping triangles. From the
Saxon lesson and its deck (~/Documents/adv_math/problem_sets/ps_030/slides/deck_030.typ):
examples 30.1-30.6 and Problem Set 30, problems 6-9.

    1  the resultant of two vectors:        4/20° + 7/-230°                     6.77/96.27°
    2  the equilibrant:                     4/50° lb and -6/170° lb             8.72/193.40° lb
    3  the vector to add for a resultant:   20/30° newtons to get 25/0° newtons 12.61/-52.48° newtons
    4  overlapping triangles, a shared side:   given AB = DC, BD = CA; prove triangle ABD = triangle DCA
    5  overlapping triangles, a shared angle:  given PQ = RQ, QY = QX; prove triangle PQY = triangle RQX
    6  a part, by CPCTC:                       given XZ = YZ, XV perp YZ, YU perp XZ; prove XV = YU

Vectors are written as the book writes polar form, r/θ° (Lesson 14's notation, the
angle underlined), though this deck writes r∠θ.

The key's vectors come out as the deck's do: each vector's components rounded to
two places (half up), added, then R and the related angle from the rounded
components, each to two places, and the angle placed by the quadrant. That is the
book's method; the exact values can differ in the last place (30.1: 96.27° by the
book, 96.28° exactly). Types 1 and 2 give the angle from 0° to 360° (30.1, problems
6 and 7); Type 3 gives it from -180° to 180° (30.3: -52.48°). The equilibrant is
written with a positive magnitude, 8.72/193.40° lb, where the deck writes 30.2's as
-8.72/13.40° lb; both are accepted. Only the polar form is keyed (30.1 and 30.3 also
give the î ĵ form along the way).

check() for the vectors reads the prompt's numbers and accepts the answer if it is
the book's stepwise result or the exact result rounded, in the type's angle range
and with the story's unit.

The proofs (Types 4-6) build on Lessons 9 and 15. Three figures, each a "family"
with its points named in an order of roles:
    bowtie T1 B1 B2 T2       a shared base B1 B2; T1 joined to B1 and B2, T2 joined to
                             B2 and B1 (the joins to the far base point cross): 30.4
                             (named B A D C), problems 8 (P Q R S) and 9 (A B C D).
                             With right angles given it is drawn as a rectangle.
    fork  A L R P Q          a triangle's sides A L and A R (not L R), P on A L, Q on
                             A R, segments L Q and R P crossing: 30.5 (Q P R X Y).
    cross A L R P Q          the same with the base L R: 30.6 (Z X Y U V).
Both cevian figures are drawn isosceles, P and Q the feet of the altitudes, so a
perpendicular given is true of the drawing.

The key writes the deck's rows: each given in the problem's order, "Given" (the
perpendiculars together in one row, as 30.6 has them), each followed by what it
gives: perpendiculars make right angles ("Perpendicular lines intersect to form
right angles"), right angles are congruent ("All right angles are congruent");
then the reflexive side or angle; for AAAS the third angles; the triangles and
the postulate (SSS, SAS, AAAS); a part by CPCTC. 30.6's deck has the reflexive
angle first and the given side after the third angles; the key keeps the givens
first, and the check accepts the deck's order. For a part, the left triangle is
the part's first letter, the vertex off the part, the part's second letter (30.6:
triangle XZV = triangle YZU).

check() is Lesson 15's proof checker, row by row, with these rules added: a
"right angles" row from perpendiculars needs the stated perpendiculars to meet at
each angle's vertex, along its two rays; "All right angles are congruent" needs both
angles known right; a reflexive row may be an angle.

The types split the types file's proof heading by the move: Type 4's triangles
share a side, Type 5's an angle (each proved congruent), Type 6 proves a part.

No skipped sources: every proof here is a congruence from givens about a figure.

A problem: dict(type, prompt, answer, source; story for Types 1-3).
    1  story "sum" or "polar";  prompt "4/20 degree + 7/-230 degree";  answer "6.77/96.27 degree"
    2  story "lb" (forces) or "polar";  prompt "4/50 degree + -6/170 degree";  answer "8.72/193.40 degree lb"
    3  story "newtons" or "lb";  prompt "20/30 degree; 25/0 degree";  answer "12.61/-52.48 degree newtons"
    4-6  prompt "cross Z X Y U V; X Z = Y Z, X V perp Y Z, Y U perp X Z; show X V = Y U"
         answer "X Z = Y Z | given; X V perp Y Z and Y U perp X Z | given; right angle Z V X and angle Z U Y |
                 perpright; angle Z V X = angle Z U Y | allright; angle Z = angle Z | reflexive; ..."
"""
import itertools, math, re
from decimal import Decimal
from .. import gen
from ..gen import need
from ..typst import esc
from . import lesson_figures as fig
from . import adv_lesson_9 as L9
from . import adv_lesson_15 as L15
from .adv_lesson_14 import two, polar_math

NAME = FAMILY = "adv_lesson_30"
FIXED = False
TITLE = "Lesson 30: Addition of Vectors, Overlapping Triangles"
INSTRUCTIONS = "Solve."
COURSES = {"Advanced Math": "Lessons"}
PREAMBLE = fig.PREAMBLE

PROOF = "Write a two-column proof."
TYPES = [
    dict(key="1", title="The Resultant of Two Vectors",
         look="Two vectors in polar form, $r slash theta degree$, to add.",
         move="Write each vector's horizontal and vertical components, $r cos theta$ and $r sin theta$, to two "
              "places. Add the $hat(i)$ parts and the $hat(j)$ parts. Then $R = sqrt(x^2 + y^2)$, the related angle "
              "from $tan^(-1) abs(y)/abs(x)$, and place the angle by the quadrant: $180 degree - 83.73 degree = 96.27 degree$."),
    dict(key="2", title="The Equilibrant",
         look="Forces acting together, and the force that balances them.",
         move="Find the resultant as in Type 1. The equilibrant has the same magnitude and the opposite direction: "
              "change the signs of both components, or add $180 degree$ to the angle."),
    dict(key="3", title="The Vector to Add for a Given Resultant",
         look="A force, and the resultant wanted; the force to add is asked for.",
         move="Write both in $hat(i)$ and $hat(j)$ components. The force to add is the resultant minus the given "
              "force: $25 hat(i) + 0 hat(j) - (17.32 hat(i) + 10 hat(j)) = 7.68 hat(i) - 10 hat(j)$. Then write it "
              "in polar form, the angle from $-180 degree$ to $180 degree$."),
    dict(key="4", title="Overlapping Triangles: A Shared Side",
         instructions=PROOF,
         look="Two triangles that overlap and share a side.",
         move="Break out the triangles. List the givens, then the shared side, congruent to itself: "
              "$overline(A D) tilde.equiv overline(A D)$, Reflexive axiom. Right angles given are congruent: All "
              "right angles are congruent. Then the triangles and the postulate.",
         space="2.6in", width="full"),
    dict(key="5", title="Overlapping Triangles: A Shared Angle",
         instructions=PROOF,
         look="Two triangles that overlap and share an angle.",
         move="Separate the triangles. List the givens, then the shared angle, congruent to itself: "
              "$angle Q tilde.equiv angle Q$, Reflexive axiom. Then the triangles, SAS with the angle between the "
              "sides, or AAAS.",
         space="2.6in", width="full"),
    dict(key="6", title="Overlapping Triangles: A Part by CPCTC",
         instructions=PROOF,
         look="Two segments or angles to prove congruent, in overlapping triangles.",
         move="Find the overlapping triangles that hold the parts. Perpendicular lines make right angles, and all "
              "right angles are congruent. With two pairs of angles, the third angles are congruent too. Prove the "
              "triangles congruent (AAAS), then the parts by CPCTC.",
         space="3in", width="full"),
]
T = gen.Types(TYPES, INSTRUCTIONS, space="1.5in", width="full")
TYPE, KEYS, ENTRIES, ENTRY = T.TYPE, T.KEYS, T.ENTRIES, T.ENTRY
label, entry_key, type_of, heading, hint, special, type_instructions = T.functions()

VECTOR_TYPES, PROOF_TYPES = ("1", "2", "3"), ("4", "5", "6")

def initial_seen():
    return set()

def seen_key(p):
    return (NAME, p["type"], p["prompt"])

# ==================================================================
# Vectors
# ==================================================================
MAGS = tuple(range(2, 26))
ANGLES = tuple(a for a in range(-359, 360) if a % 90)
TARGET_ANGLES = tuple(range(-359, 360))                  # 30.3's resultant is 25/0°
UNITS = ("lb", "newtons")

def vec_text(r, a):
    return f"{r}/{a} degree"

POLAR = re.compile(r"(-?\d+(?:\.\d+)?)/(-?\d+(?:\.\d+)?) degree")

def read_vecs(s):
    out = [(Decimal(m.group(1)), Decimal(m.group(2))) for m in POLAR.finditer(s)]
    if not out:
        raise ValueError("write vectors like 4/20 degree")
    return out

def comps(r, a):
    """The book's components, each to two places (half up)."""
    r, a = float(r), math.radians(float(a))
    return Decimal(two(r * math.cos(a))), Decimal(two(r * math.sin(a)))

def place(x, y, related, signed):
    """The angle of (x, y) from its related angle: 0° to 360°, or -180° to 180° (signed)."""
    if x > 0 and y > 0:
        th = related
    elif x < 0 and y > 0:
        th = 180 - related
    elif x < 0 and y < 0:
        th = 180 + related if not signed else -(180 - related)
    else:
        th = 360 - related if not signed else -related
    return th

def stepwise(x, y, signed):
    """(R, θ) as text, the book's way, from components already to two places."""
    R = Decimal(two(math.hypot(float(x), float(y))))
    rel = Decimal(two(math.degrees(math.atan(abs(float(y)) / abs(float(x))))))
    return str(R), str(place(x, y, rel, signed))

def exact(x, y, signed):
    R = two(math.hypot(x, y))
    th = math.degrees(math.atan2(y, x))
    if not signed:
        th %= 360
    return R, two(th)

def target(typ, vecs):
    """(x, y) of what's asked: the book's rounded components, and the exact ones."""
    cs = [comps(r, a) for r, a in vecs]
    ex = [(float(r) * math.cos(math.radians(float(a))), float(r) * math.sin(math.radians(float(a)))) for r, a in vecs]
    if typ == "3":                                       # resultant minus the given force
        (gx, gy), (tx, ty) = cs
        (ex1, ey1), (ex2, ey2) = ex
        return (tx - gx, ty - gy), (ex2 - ex1, ey2 - ey1)
    X, Y = sum(c[0] for c in cs), sum(c[1] for c in cs)
    EX, EY = sum(e[0] for e in ex), sum(e[1] for e in ex)
    if typ == "2":
        X, Y, EX, EY = -X, -Y, -EX, -EY
    return (X, Y), (EX, EY)

def unit_of(typ, story):
    return story if (typ == "2" and story == "lb") or typ == "3" else ""

def vector_answer(typ, story, prompt):
    (X, Y), _ = target(typ, read_vecs(prompt))
    if X == 0 or Y == 0:
        raise ValueError("a vector off the axes")
    R, th = stepwise(X, Y, typ == "3")
    u = unit_of(typ, story)
    return f"{R}/{th} degree" + (f" {u}" if u else "")

def vectors_ok(typ, vecs):
    """Components clear of the axes (so the rounding can't change the quadrant), R at least 1."""
    (X, Y), _ = target(typ, vecs)
    return abs(X) >= Decimal("0.5") and abs(Y) >= Decimal("0.5") and math.hypot(float(X), float(Y)) >= 1

def t1(story, r1, a1, r2, a2):
    return story, f"{vec_text(r1, a1)} + {vec_text(r2, a2)}"

def t1_ok(story, r1, a1, r2, a2):
    return (story in ("sum", "polar") and abs(r1) in MAGS and r2 in MAGS and a1 in ANGLES and a2 in ANGLES
            and vectors_ok("1", [(Decimal(r1), Decimal(a1)), (Decimal(r2), Decimal(a2))]))

def t2(story, r1, a1, r2, a2):
    return story, f"{vec_text(r1, a1)} + {vec_text(r2, a2)}"

def t2_ok(story, r1, a1, r2, a2):
    return (story in ("lb", "polar") and abs(r1) in MAGS and (abs(r2) if story == "lb" else r2) in MAGS and a1 in ANGLES and a2 in ANGLES
            and vectors_ok("2", [(Decimal(r1), Decimal(a1)), (Decimal(r2), Decimal(a2))]))

def t3(story, r1, a1, r2, a2):
    """r1/a1 given, r2/a2 the resultant wanted."""
    return story, f"{vec_text(r1, a1)}; {vec_text(r2, a2)}"

def t3_ok(story, r1, a1, r2, a2):
    return (story in UNITS and r1 in MAGS and r2 in MAGS and a1 in ANGLES and a2 in TARGET_ANGLES
            and vectors_ok("3", [(Decimal(r1), Decimal(a1)), (Decimal(r2), Decimal(a2))]))

def signed_mag(r):
    return r.choice(MAGS) * (-1 if r.random() < 0.3 else 1)

def vec_pick(typ, story):
    def pick(r):
        if typ == "3":
            a2 = r.choice((0, 0) + TARGET_ANGLES[::10])
            p = dict(story=story, r1=r.choice(MAGS), a1=r.choice(ANGLES), r2=r.choice(MAGS), a2=a2)
        else:
            r2 = signed_mag(r) if story == "lb" else r.choice(MAGS)      # no "+ -16/181°": 30.2's "and -6/170° lb"
            p = dict(story=story, r1=signed_mag(r), a1=r.choice(ANGLES), r2=r2, a2=r.choice(ANGLES))
        need({"1": t1_ok, "2": t2_ok, "3": t3_ok}[typ](**p))
        return p
    return pick

def check_vector(p):
    typ, story = p["type"], p["story"]
    vecs = read_vecs(p["prompt"])
    u = unit_of(typ, story)
    ans = " ".join(p["answer"].split())
    m = re.fullmatch(r"(-?\d+\.\d\d)/(-?\d+\.\d\d) degree" + (f" {u}" if u else ""), ans)
    if not m:
        return False
    R, th = m.group(1), m.group(2)
    (X, Y), (EX, EY) = target(typ, vecs)
    signed = typ == "3"
    lo, hi = (-180, 180) if signed else (0, 360)
    if not (lo < float(th) <= hi if signed else lo <= float(th) < hi):
        return False
    if float(R) == 0:
        return False
    if R.startswith("-"):                                # -8.72/13.40 degree (30.2's deck) is 8.72/193.40 degree
        t = Decimal(th) + 180
        if signed:
            t = t - 360 if t > 180 else t
        else:
            t = t - 360 if t >= 360 else t
        R, th = R[1:], str(t)
    return (R, th) in (stepwise(X, Y, signed), exact(EX, EY, signed))

# ==================================================================
# Proofs
# ==================================================================
SIZE = {"bowtie": 4, "fork": 5, "cross": 5}
CHAINS = {
    "bowtie": ((1, 2), (0, 1), (3, 2), (0, 2), (3, 1)),
    "fork": ((0, 3, 1), (0, 4, 2), (1, 4), (2, 3)),
    "cross": ((0, 3, 1), (0, 4, 2), (1, 4), (2, 3), (1, 2)),
}

def foot(p, a, b):
    """The foot of the perpendicular from p to line a b."""
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    return ax + t * dx, ay + t * dy

def layout(family, rect):
    if family == "bowtie":
        if rect:
            return [(0.0, 2.4), (0.0, 0.0), (3.4, 0.0), (3.4, 2.4)]    # problem 8: right angles at the base
        return [(-0.6, 2.2), (0.0, 0.0), (3.4, 0.0), (4.0, 2.2)]       # 30.4, problem 9: the tops flare out
    A, L, R = (1.6, 3.4), (0.0, 0.0), (3.2, 0.0)
    return [A, L, R, foot(R, A, L), foot(L, A, R)]                    # P, Q: the feet of the altitudes

class Figure(L9.Figure):
    """Lesson 9's figure machinery for this lesson's families."""
    def __init__(self, family, names, rect=False, perps=()):
        if family not in SIZE:
            raise ValueError("start with " + ", ".join(SIZE))
        if len(names) != SIZE[family] or len(set(names)) != len(names):
            raise ValueError(f"name the {SIZE[family]} points of the {family} with different letters")
        if rect and family != "bowtie":
            raise ValueError("right angles are given in the bowtie")
        self.family, self.names, self.rect = family, tuple(names), rect
        self.chains = [tuple(names[i] for i in c) for c in CHAINS[family]]
        self.pts = dict(zip(self.names, layout(family, rect)))
        self._rays, self._tris, self._ang = {}, None, {}
        for (a, b), (c, d) in perps:
            self.meet((a, b), (c, d))
            u, w = self.vec(a, b), self.vec(c, d)
            if abs(u[0] * w[0] + u[1] * w[1]) > 1e-9 * math.hypot(*u) * math.hypot(*w):
                raise ValueError(f"{a}{b} and {c}{d} aren't perpendicular in this figure")

    def chain(self, a, b):
        if a == b or a not in self.names or b not in self.names:
            return None
        for c in self.chains:
            if a in c and b in c:
                return c
        return None

    def measure(self, v, p, q):
        return L15.abs_angle(self, v, p, q)

# ------------------------------------------------------------------
# Facts: Lesson 9's, right angles, and perpendiculars together
# ------------------------------------------------------------------
LT = r"([A-Z])"
RIGHTS = re.compile(rf"right angle {LT} {LT} {LT}(?: and angle {LT} {LT} {LT})?")

def parse_fact(s):
    """Lesson 9's facts (seg, ang, perp, tri), ("right", ((p, v, q), ...)), and
    ("perps", (perp, perp)) for "X V perp Y Z and Y U perp X Z"."""
    s = " ".join(s.split())
    m = RIGHTS.fullmatch(s)
    if m:
        g = m.groups()
        angs = (g[:3],) + ((g[3:],) if g[3] else ())
        return ("right", angs)
    if " perp " in s and " and " in s:
        return ("perps", tuple(L9.parse_fact(x) for x in s.split(" and ")))
    f = L9.parse_fact(s)
    if f[0] == "mid":
        raise ValueError("this lesson's givens: congruences, right angles, or perpendiculars")
    return f

def fact_text(f):
    if f[0] == "right":
        return "right " + " and ".join(f"angle {' '.join(a)}" for a in f[1])
    if f[0] == "perps":
        return " and ".join(L9.fact_text(x) for x in f[1])
    return L9.fact_text(f)

def right_items(F_, perp):
    """The angles a perpendicular makes at its meeting point."""
    O = F_.meet(perp[1], perp[2])
    c1, c2 = F_.chain(*perp[1]), F_.chain(*perp[2])
    return {F_.ang(O, p, q) for p in c1 for q in c2 if O not in (p, q)}

def read(prompt):
    """(figure, givens, goal) from "cross Z X Y U V; X Z = Y Z, X V perp Y Z, Y U perp X Z; show X V = Y U"."""
    s = " ".join(prompt.split())
    parts = [x.strip() for x in s.split(";")]
    if len(parts) != 3 or not parts[2].startswith("show "):
        raise ValueError("write it like: cross Z X Y U V; X Z = Y Z, X V perp Y Z; show X V = Y U")
    head = parts[0].split()
    givens = [parse_fact(x) for x in L9.split_facts(parts[1])]
    if not givens or any(g[0] in ("tri", "perps") for g in givens):
        raise ValueError("give facts about segments and angles")
    goal = parse_fact(parts[2][5:])
    if goal[0] not in ("seg", "ang", "tri"):
        raise ValueError("prove two segments, two angles, or two triangles congruent")
    rect = any(g[0] == "right" for g in givens)
    F_ = Figure(head[0], head[1:], rect, [(g[1], g[2]) for g in givens if g[0] == "perp"])
    for g in givens:
        if g[0] in ("seg", "ang"):
            L9.item(F_, g[1], g[0]), L9.item(F_, g[2], g[0])
        elif g[0] == "right":
            for p, v, q in g[1]:
                F_.ang(v, p, q)
                if abs(F_.measure(v, p, q) - 90) > 1e-6:
                    raise ValueError(f"angle {p}{v}{q} isn't a right angle in this figure")
    return F_, givens, goal

# ------------------------------------------------------------------
# Solving: the congruence and the deck's rows
# ------------------------------------------------------------------
POSTULATES = ("SSS", "SAS", "AAAS")

class Equal(L15.Equal):
    """The givens' congruences, with every right angle equal to RIGHT."""
    def right(self, a):
        return self.eq(a, L9.RIGHT)

def closure(F_, givens):
    C = Equal()
    for g in givens:
        if g[0] in ("seg", "ang"):
            C.union(L9.item(F_, g[1], g[0]), L9.item(F_, g[2], g[0]))
        elif g[0] == "right":
            for p, v, q in g[1]:
                C.union(F_.ang(v, p, q), L9.RIGHT)
        elif g[0] == "perp":
            for a in right_items(F_, g):
                C.union(a, L9.RIGHT)
    return C

def candidates(F_, goal):
    """(t1, t2): a goal's triangles; for a segment, the left one is the part's first letter,
    the vertex off it, the part's second letter (30.6: X Z V)."""
    kind, g1, g2 = goal
    if kind == "tri":
        return [(tuple(g1), tuple(g2))]
    out = []
    for t1, t2 in L9.candidates(F_, goal):
        if kind == "seg":
            m = dict(zip(t1, t2))
            (z,) = set(t1) - set(g1)
            t1 = (g1[0], z, g1[1])
            t2 = tuple(m[x] for x in t1)
        if (t1, t2) not in out:
            out.append((t1, t2))
    return out

def solve(F_, givens, goal):
    C = closure(F_, givens)
    if goal[0] != "tri" and C.eq(L9.item(F_, goal[1], goal[0]), L9.item(F_, goal[2], goal[0])):
        return None
    best = None
    for t1, t2 in candidates(F_, goal):
        if not (F_.is_triangle(t1) and F_.is_triangle(t2)) or set(t1) == set(t2):
            continue
        if not L9.congruent_drawn(F_, t1, t2):
            continue
        s = L15.support(F_, C, t1, t2)
        for post in POSTULATES:
            if post in s and (best is None or POSTULATES.index(post) < POSTULATES.index(best[2])):
                best = (t1, t2, post)
    return best

def angle_text(t, i):
    return (t[i - 1], t[i], t[(i + 1) % 3])

def ang_name(F_, item_, t, v):
    """An angle of triangle t at v: one letter when v has two rays (angle Q), else three."""
    i = t.index(v)
    if len(F_.rays(v)) == 2:
        return (v,)
    return angle_text(t, i)

def proof_rows(F_, givens, goal):
    """[(fact, code)]: the key's two-column proof (see the docstring)."""
    found = solve(F_, givens, goal)
    if found is None:
        raise ValueError("SSS, SAS, or AAAS doesn't prove it from these givens")
    t1, t2, post = found
    C = closure(F_, givens)
    rows, perps_done = [], False
    perps = [g for g in givens if g[0] == "perp"]
    for g in givens:
        if g[0] in ("seg", "ang"):
            rows.append((g, "given"))
        elif g[0] == "right":
            rows.append((g, "given"))
            if len(g[1]) == 2:
                rows.append((("ang", g[1][0], g[1][1]), "allright"))
        elif g[0] == "perp" and not perps_done:
            perps_done = True
            rows.append((("perps", tuple(perps)) if len(perps) > 1 else perps[0], "given"))
            rights = set().union(*(right_items(F_, x) for x in perps))
            angs = [angle_text(t, i) for t in (t1, t2) for i in range(3)
                    if F_.tri_angle(t, t[i]) in rights]
            if angs:
                rows.append((("right", tuple(angs)), "perpright"))
                if len(angs) == 2:
                    rows.append((("ang", angs[0], angs[1]), "allright"))
    S, A = L9.parts(F_, t1, t2)
    used = L15.support(F_, C, t1, t2)[post]
    if post == "AAAS":
        sides = [i for i in range(3) if C.eq(*S[i])]
        given_sides = [i for i in sides if S[i][0] != S[i][1]]
        used = list(A) + [S[(given_sides or sides)[0]]]
    for a, b in used:
        if a != b:
            continue
        if a[0] == "s":
            i = next(j for j in range(3) if S[j][0] == a)
            x, y = sorted((i, (i + 1) % 3))
            rows.append((("seg", (t1[x], t1[y]), (t1[x], t1[y])), "reflexive"))
        else:
            v = a[1]
            n = ang_name(F_, a, t1, v)
            rows.append((("ang", n, n), "reflexive"))
    if post == "AAAS":
        for i in range(3):
            if not C.eq(*A[i]) and A[i][0] != A[i][1]:
                rows.append((("ang", angle_text(t1, i), angle_text(t2, i)), "third"))
    if goal[0] != "tri" and any(same_fact(F_, f, goal) for f, _ in rows):
        raise ValueError("the goal follows before the triangles are congruent")   # third angles gave it
    rows.append((("tri", tuple(t1), tuple(t2)), post))
    if goal[0] != "tri":
        rows.append((goal, "CPCTC"))
    return rows

def answer_text_of(rows):
    return "; ".join(f"{fact_text(f)} | {code}" for f, code in rows)

def proof_answer(prompt):
    F_, givens, goal = read(prompt)
    return answer_text_of(proof_rows(F_, givens, goal))

def kind_of(prompt):
    """4: triangles sharing a side; 5: sharing an angle; 6: a part."""
    F_, givens, goal = read(prompt)
    if goal[0] != "tri":
        return "6"
    rows = proof_rows(F_, givens, goal)
    shared = [f for f, c in rows if c == "reflexive"]
    if any(f[0] == "ang" for f in shared):
        return "5"
    return "4" if shared else None

# ------------------------------------------------------------------
# The givens and goals each family draws from, in role letters
# ------------------------------------------------------------------
CANDS = {
    "bowtie": ["right angle {0} {1} {2} and angle {3} {2} {1}", "{0} {1} = {3} {2}", "{1} {0} = {2} {3}",
               "{0} {2} = {3} {1}", "angle {0} {1} {2} = angle {3} {2} {1}",
               "angle {1} {0} {2} = angle {2} {3} {1}", "angle {0} {2} {1} = angle {3} {1} {2}"],
    "fork": ["{1} {0} = {2} {0}", "{0} {4} = {0} {3}", "{1} {4} = {2} {3}", "angle {0} {1} {4} = angle {0} {2} {3}",
             "angle {0} {4} {1} = angle {0} {3} {2}", "{1} {4} perp {2} {0}", "{2} {3} perp {1} {0}"],
}
CANDS["cross"] = CANDS["fork"] + ["{1} {3} = {2} {4}", "angle {0} {1} {2} = angle {0} {2} {1}"]
GOALS = {
    "bowtie": ["triangle {0} {1} {2} = triangle {3} {2} {1}", "triangle {1} {0} {2} = triangle {2} {3} {1}",
               "{0} {2} = {3} {1}", "{0} {1} = {3} {2}", "angle {1} {0} {2} = angle {2} {3} {1}",
               "angle {0} {2} {1} = angle {3} {1} {2}"],
    "fork": ["triangle {1} {0} {4} = triangle {2} {0} {3}", "{1} {4} = {2} {3}", "{0} {4} = {0} {3}",
             "angle {0} {1} {4} = angle {0} {2} {3}", "angle {0} {4} {1} = angle {0} {3} {2}"],
}
GOALS["cross"] = GOALS["fork"] + ["triangle {1} {2} {4} = triangle {2} {1} {3}"]
MOST = 3
FAMILIES = tuple(CANDS)

def build(family, names, givens, goal):
    return (f"{family} {' '.join(names)}; {', '.join(CANDS[family][i].format(*names) for i in givens)}; "
            f"show {GOALS[family][goal].format(*names)}")

def enumerate_combos(kind, family):
    """Every (givens, goal) of the type in the family: proved, with every given needed."""
    names = tuple("ABCDE"[:SIZE[family]])
    proved = {}
    for size in range(1, MOST + 1):
        for sub in itertools.combinations(range(len(CANDS[family])), size):
            for g in range(len(GOALS[family])):
                try:
                    F_, givens, goal = read(build(family, names, sub, g))
                    proved[sub, g] = bool(proof_rows(F_, givens, goal))
                except ValueError:
                    proved[sub, g] = False
    out = []
    for (sub, g), ok in proved.items():
        if not ok or any(proved.get((tuple(x for x in sub if x != i), g)) for i in sub):
            continue
        if kind_of(build(family, names, sub, g)) == kind:
            out.append((sub, g))
    return tuple(sorted(out))

COMBOS = {   # (type, family): (givens, goal) -- enumerate_combos() made it; tests/test_adv_lesson_30.py remakes it
    ('4', 'bowtie'): (((0, 1), 0), ((0, 1), 1), ((0, 2), 0), ((0, 2), 1), ((0, 5), 0), ((0, 5), 1), ((0, 6), 0),
        ((0, 6), 1), ((1, 3), 0), ((1, 3), 1), ((1, 4), 0), ((1, 4), 1), ((2, 3), 0), ((2, 3), 1), ((2, 4), 0),
        ((2, 4), 1), ((3, 6), 0), ((3, 6), 1), ((4, 5), 0), ((4, 5), 1), ((4, 6), 0), ((4, 6), 1), ((5, 6), 0),
        ((5, 6), 1),),
    ('4', 'cross'): (((2, 7), 5), ((5, 6, 8), 5), ((7, 8), 5),),
    ('5', 'fork'): (((0, 1), 0), ((0, 3), 0), ((0, 4), 0), ((0, 5, 6), 0), ((1, 3), 0), ((1, 4), 0),
        ((1, 5, 6), 0), ((2, 3), 0), ((2, 4), 0), ((2, 5, 6), 0),),
    ('5', 'cross'): (((0, 1), 0), ((0, 3), 0), ((0, 4), 0), ((0, 5, 6), 0), ((1, 3), 0), ((1, 4), 0),
        ((1, 5, 6), 0), ((2, 3), 0), ((2, 4), 0), ((2, 5, 6), 0),),
    ('6', 'bowtie'): (((0, 1), 2), ((0, 1), 4), ((0, 1), 5), ((0, 2), 2), ((0, 2), 4), ((0, 2), 5), ((0, 5), 2),
        ((0, 5), 3), ((0, 6), 2), ((0, 6), 3), ((1, 3), 4), ((1, 3), 5), ((1, 4), 2), ((1, 4), 4), ((1, 4), 5),
        ((2, 3), 4), ((2, 3), 5), ((2, 4), 2), ((2, 4), 4), ((2, 4), 5), ((3, 6), 3), ((3, 6), 4), ((4, 5), 2),
        ((4, 5), 3), ((4, 6), 2), ((4, 6), 3), ((5, 6), 2), ((5, 6), 3),),
    ('6', 'fork'): (((0, 1), 1), ((0, 1), 3), ((0, 1), 4), ((0, 2, 3), 4), ((0, 3), 1), ((0, 3), 2), ((0, 4), 1),
        ((0, 4), 2), ((0, 5, 6), 1), ((0, 5, 6), 2), ((1, 2, 4), 3), ((1, 3), 1), ((1, 4), 1), ((1, 5, 6), 1),
        ((2, 3), 2), ((2, 4), 2), ((2, 5, 6), 2),),
    ('6', 'cross'): (((0, 1), 1), ((0, 1), 3), ((0, 1), 4), ((0, 2, 3), 4), ((0, 3), 1), ((0, 3), 2), ((0, 4), 1),
        ((0, 4), 2), ((0, 5, 6), 1), ((0, 5, 6), 2), ((1, 2, 4), 3), ((1, 3), 1), ((1, 4), 1), ((1, 5, 6), 1),
        ((2, 3), 2), ((2, 4), 2), ((2, 5, 6), 2), ((5, 6, 8), 1), ((7, 8), 1),),
}

def combos(kind, family):
    return COMBOS.get((kind, family), ())

ALPHA = L9.ALPHA

def names_ok(family, names):
    if len(set(names)) != len(names) or not all(n in ALPHA for n in names):
        return False
    idx = [ALPHA.index(n) for n in names]
    if family == "bowtie":                               # a run in role order, or 30.4's B A D C
        a = min(idx)
        return idx == [a, a + 1, a + 2, a + 3] or idx == [a + 1, a, a + 3, a + 2]
    apex, left, right, p, q = idx                        # three letters in a run, then two
    tri = sorted((apex, left, right))
    return (tri == list(range(tri[0], tri[0] + 3)) and left < right and apex in (tri[1], tri[2])
            and q == p + 1)

def pick_names(r, family):
    while True:
        if family == "bowtie":
            i = r.randrange(len(ALPHA) - 3)
            run = ALPHA[i:i + 4]
            names = tuple(run) if r.random() < 0.6 else (run[1], run[0], run[3], run[2])
        else:
            i, j = r.randrange(len(ALPHA) - 2), r.randrange(len(ALPHA) - 1)
            a, b, c = ALPHA[i:i + 3]
            names = (b, a, c) if r.random() < 0.5 else (c, a, b)
            names += (ALPHA[j], ALPHA[j + 1])
        if names_ok(family, names):
            return names

def proof_pick(kind, family):
    def pick(r):
        sub, g = r.choice(combos(kind, family))
        return dict(family=family, names=pick_names(r, family), givens=sub, goal=g)
    return pick

def proof_ok(family, names, givens, goal):
    return (family in FAMILIES and names_ok(family, names)
            and any((tuple(givens), goal) in combos(k, family) for k in PROOF_TYPES))

# ------------------------------------------------------------------
# The check: Lesson 15's proof checker, with this lesson's rows
# ------------------------------------------------------------------
CODES = ("given", "perpright", "allright", "third", "reflexive", "SSS", "SAS", "AAAS", "CPCTC")
ROW = re.compile(rf"(.+?) \| ({'|'.join(CODES)})")

def same_fact(F_, f, g):
    if f[0] == "right" and g[0] == "right":
        return {F_.ang(v, p, q) for p, v, q in f[1]} == {F_.ang(v, p, q) for p, v, q in g[1]}
    if f[0] == "perp" and g[0] == "perp":
        return {frozenset(f[1]), frozenset(f[2])} == {frozenset(g[1]), frozenset(g[2])}
    if f[0] in ("right", "perp", "perps") or g[0] in ("right", "perp", "perps"):
        return False
    return L15.same_fact(F_, f, g)

def check_proof(F_, givens, goal, answer):
    rows = [ROW.fullmatch(" ".join(x.split())) for x in answer.split(";")]
    if not rows or not all(rows):
        return False
    E = Equal()
    reflexive, rights, perps, stated, proved = set(), set(), [], [], []

    def known(a, b):
        return a in reflexive if a == b else E.eq(a, b)

    def pair(f):
        return L9.item(F_, f[1], f[0]), L9.item(F_, f[2], f[0])

    def item_of(a):
        return F_.ang1(a[0]) if len(a) == 1 else F_.ang(a[1], a[0], a[2])

    last = None
    for m in rows:
        f, code = parse_fact(m.group(1)), m.group(2)
        if code == "given":
            parts_ = list(f[1]) if f[0] == "perps" else [f]
            for x in parts_:
                if not any(same_fact(F_, x, g) for g in givens):
                    return False
                stated.append(x)
                if x[0] in ("seg", "ang"):
                    E.union(*pair(x))
                elif x[0] == "right":
                    rights.update(item_of(a) for a in x[1])
                elif x[0] == "perp":
                    perps.append(x)
        elif code == "perpright":
            if f[0] != "right":
                return False
            made = set().union(*(right_items(F_, x) for x in perps)) if perps else set()
            items = [item_of(a) for a in f[1]]
            if not all(i in made for i in items):
                return False
            rights.update(items)
        elif code == "allright":
            if f[0] != "ang" or not all(i in rights for i in pair(f)):
                return False
            E.union(*pair(f))
        elif code == "third":
            if f[0] != "ang" or not L15.third_ok(F_, pair(f), known):
                return False
            E.union(*pair(f))
        elif code == "reflexive":
            if f[0] not in ("seg", "ang"):
                return False
            a, b = pair(f)
            if a != b:
                return False
            reflexive.add(a)
        elif code in POSTULATES:
            if f[0] != "tri" or not L15.postulate_ok(F_, code, f[1], f[2], known):
                return False
            proved.append((f[1], f[2]))
        else:                                            # CPCTC
            if f[0] not in ("seg", "ang") or not any(L9.corresponds(F_, f, t1, t2) for t1, t2 in proved):
                return False
            E.union(*pair(f))
        last = f
    every_given = all(any(same_fact(F_, g, s) for s in stated) for g in givens)
    return every_given and last is not None and same_fact(F_, last, goal)

# ==================================================================
# Templates, drawing, checking
# ==================================================================
TEMPLATES = {
    "1": [(vec_pick("1", "sum"), t1), (vec_pick("1", "polar"), t1)],
    "2": [(vec_pick("2", "lb"), t2), (vec_pick("2", "polar"), t2)],
    "3": [(vec_pick("3", "newtons"), t3), (vec_pick("3", "lb"), t3)],
    "4": [(proof_pick("4", "bowtie"), build), (proof_pick("4", "cross"), build)],
    "5": [(proof_pick("5", "fork"), build), (proof_pick("5", "cross"), build)],
    "6": [(proof_pick("6", "bowtie"), build), (proof_pick("6", "fork"), build), (proof_pick("6", "cross"), build)],
}
RANGES = {t1: t1_ok, t2: t2_ok, t3: t3_ok, build: proof_ok}

def in_range(build_, params):
    """Every parameter inside its named range: the random draw can pick these."""
    return bool(RANGES[build_](**params))

def answer_of(typ, prompt, story=None):
    if typ in VECTOR_TYPES:
        return vector_answer(typ, story, prompt)
    return proof_answer(prompt)

def draw(entry, r, tpl):
    pick, build_ = TEMPLATES[entry][tpl]
    params = pick(r)
    if entry in VECTOR_TYPES:
        story, prompt = build_(**params)
        return dict(story=story, prompt=prompt, answer=vector_answer(entry, story, prompt))
    prompt = build_(**params)
    need(kind_of(prompt) == entry)
    return dict(prompt=prompt, answer=proof_answer(prompt))

def check(p):
    try:
        if p["type"] in VECTOR_TYPES:
            return "checked" if check_vector(p) else "failed"
        F_, givens, goal = read(p["prompt"])
        if kind_of(p["prompt"]) != p["type"]:
            return "failed"
        return "checked" if check_proof(F_, givens, goal, p["answer"]) else "failed"
    except (ValueError, KeyError, AttributeError, TypeError, IndexError, StopIteration):
        return "unchecked"

generate = gen.generator(NAME, draw, check, seen_key, lambda e: len(TEMPLATES[e]))

# ==================================================================
# Showing
# ==================================================================
VEC_TEXT = {
    ("1", "sum"): "Find the resultant of {v}.",
    ("1", "polar"): "Find the resultant of {v}. Write the answer in polar form.",
    ("2", "lb"): "The two forces (where lb = pounds) {a} lb and {b} lb are applied to an object. Find the "
                 "equilibrant of the forces.",
    ("2", "polar"): "Find the equilibrant of {v}. Write the answer in polar form.",
    ("3", "newtons"): "What vector force must be added to a force of {a} newtons to obtain a resultant of {b} newtons?",
    ("3", "lb"): "What vector force must be added to a force of {a} lb to obtain a resultant of {b} lb?",
}

def vec_plain(v):
    r, _, th = v.partition("/")
    return f"{r}/{th.replace(' degree', '°')}".replace("-", "−")

def vector_statement(p, plain):
    vs = [m.group(0) for m in POLAR.finditer(p["prompt"])]
    show = vec_plain if plain else (lambda v: f"${polar_math(v)}$")
    words = VEC_TEXT[p["type"], p["story"]]
    pieces = re.split(r"(\{[abv]\})", words)
    out = ""
    for piece in pieces:
        if piece == "{v}":
            out += (" + " if plain else " $+$ ").join(show(v) for v in vs)
        elif piece in ("{a}", "{b}"):
            out += show(vs[0 if piece == "{a}" else 1])
        else:
            out += piece if plain else esc(piece)
    return out

def vector_answer_shown(p, plain):
    m = re.fullmatch(r"(\S+ degree)(?: (\w+))?", p["answer"])
    if not m:
        return p["answer"] if plain else esc(p["answer"])
    v = vec_plain(m.group(1)) if plain else f"${polar_math(m.group(1))}$"
    return v + (f" {m.group(2)}" if m.group(2) else "")

REASONS = {
    "given": "Given",
    "perpright": "Perpendicular lines intersect to form right angles",
    "allright": "All right angles are congruent",
    "third": "If two angles in one triangle are congruent to two angles in a second triangle, then the third "
             "angles are congruent",
    "reflexive": "Reflexive axiom",
    "SSS": "#emph[SSS] congruency postulate", "SAS": "#emph[SAS] congruency postulate",
    "AAAS": "#emph[AAAS] congruency postulate", "CPCTC": "#emph[CPCTC]",
}

def seg_m(s):
    return f"overline({' '.join(s)})"

def fact_typst(f):
    kind = f[0]
    if kind == "right":
        names = " and ".join(f"$angle {' '.join(a)}$" for a in f[1])
        return f"{names} {'are right angles' if len(f[1]) > 1 else 'is a right angle'}"
    if kind == "perps":
        return " and ".join(fact_typst(x) for x in f[1])
    if kind == "perp":
        return f"${seg_m(f[1])} perp {seg_m(f[2])}$"
    return L15.fact_typst(f)

def fact_plain(f):
    kind = f[0]
    if kind == "right":
        names = " and ".join(f"∠{''.join(a)}" for a in f[1])
        return f"{names} {'are right angles' if len(f[1]) > 1 else 'is a right angle'}"
    if kind == "perps":
        return " and ".join(fact_plain(x) for x in f[1])
    return L15.fact_plain(f)

def statement(p, show=fact_typst):
    F_, givens, goal = read(p["prompt"])
    return f"Given: {L9.listed([show(g) for g in givens])}. Write a two-column proof to prove: {show(goal)}."

def figure(p, unit="1cm"):
    F_, givens, _ = read(p["prompt"])
    rights = [(v, p_, q) for g in givens if g[0] == "right" for p_, v, q in g[1]]
    wide, tall = (4.2, 2.6) if F_.family == "bowtie" else (3.4, 3.0)
    return fig.marked(F_.pts, F_.chains, rights=rights, wide=wide, tall=tall, unit=unit)

def rows_of(answer):
    out = []
    for x in answer.split(";"):
        m = ROW.fullmatch(" ".join(x.split()))
        out.append((parse_fact(m.group(1)), m.group(2)))
    return out

def proof_table(p):
    rows = rows_of(p["answer"])
    cells = ["[#smallcaps[Statements]]", "[#smallcaps[Reasons]]"]
    for i, (f, code) in enumerate(rows, 1):
        cells += [f"[{i}. {fact_typst(f)}]", f"[{i}. {REASONS[code]}]"]
    n = len(rows)
    return ("#table(columns: (auto, 1fr), inset: (x: 0.5em, y: 0.3em), align: left, "
            "stroke: (x, y) => (left: if x == 1 { 0.6pt } else { none }, "
            f"bottom: if y == 0 or y == {n} {{ 0.6pt }} else {{ none }}), " + ", ".join(cells) + ")")

def typst(p, gap="0.3em"):
    if p["type"] in VECTOR_TYPES:
        return vector_statement(p, plain=False)
    try:
        s, f = statement(p), figure(p)
    except ValueError:
        return esc(p["prompt"])
    return f"{s} #v(0.4em) #align(center)[{f}]"

def answer_typst(p):
    if p["type"] in VECTOR_TYPES:
        return vector_answer_shown(p, plain=False)
    try:
        return proof_table(p)
    except (ValueError, AttributeError):
        return esc(p["answer"])

SLIDE_UNIT = "1.6cm"

def slide_typst(p, key=False):
    """Proofs: the words and the proof (hidden on the question slide) beside the figure,
    which stays put. Vectors use the default slide."""
    if p["type"] in VECTOR_TYPES:
        return None
    try:
        f, s = figure(p, SLIDE_UNIT), statement(p)
    except (ValueError, AttributeError, KeyError):
        return None
    ans = answer_typst(p)
    shown = f"#text(fill: red)[{ans}]" if key else f"#hide[{ans}]"
    return (f"#grid(columns: (1fr, auto), column-gutter: 1.2em, align: horizon, "
            f"[{s} #v(0.6em) #text(size: 0.8em)[{shown}]], [{f}])")

def text(p):
    if p["type"] in VECTOR_TYPES:
        return vector_statement(p, plain=True)
    try:
        return statement(p, fact_plain) + "   [figure]"
    except ValueError:
        return p["prompt"]

def answer_text(p):
    if p["type"] in VECTOR_TYPES:
        return vector_answer_shown(p, plain=True)
    try:
        rows = rows_of(p["answer"])
    except (ValueError, AttributeError):
        return p["answer"]
    plain = lambda c: re.sub(r"#emph\[(\w+)\]", r"\1", REASONS[c])
    return "\n".join(f"{i}. {fact_plain(f)}   {plain(c)}" for i, (f, c) in enumerate(rows, 1))

def height(p):
    return 0.4 if p["type"] in VECTOR_TYPES else 2.9

# ==================================================================
# Editing
# ==================================================================
EXAMPLE = {"1": "4/20 degree + 7/-230 degree", "2": "4/50 degree + -6/170 degree", "3": "20/30 degree; 25/0 degree",
           "4": "bowtie A B C D; A B = D C, A C = D B; show triangle A B C = triangle D C B",
           "5": "fork Q P R X Y; P Q = R Q, Q Y = Q X; show triangle P Q Y = triangle R Q X",
           "6": "cross Z X Y U V; X Z = Y Z, X V perp Y Z, Y U perp X Z; show X V = Y U"}

def clean(t):
    return " ".join(t.replace("−", "-").replace("°", " degree").split())

def edit_text(p):
    return p["prompt"]

def from_edit(t, old):
    t = clean(t)
    typ = old["type"]
    try:
        if typ in PROOF_TYPES and kind_of(t) != typ:
            raise ValueError
        answer = answer_of(typ, t, old.get("story"))
    except (ValueError, ZeroDivisionError, StopIteration):
        raise ValueError(f"write it like: {EXAMPLE[typ]}") from None
    new = dict(old, prompt=t, answer=answer, source="edited")
    return new, check(new)

def answer_edit_text(p):
    return p["answer"]

def with_answer(p, t):
    new = dict(p, answer=clean(t) if p["type"] in VECTOR_TYPES else " ".join(t.split()))
    return new, check(new)

def selftest(n, seed):
    return gen.selftest(NAME, generate, KEYS, lambda k: label(TYPE[k]), n, seed, reset=10)
