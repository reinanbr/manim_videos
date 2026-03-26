"""
Maxwell's Equations from the Electromagnetic Field Tensor
==========================================================
Manim Community v0.20+  —  single-file, single-scene architecture.

RENDER:
    manim -pqh maxwell_tensor_proof.py MaxwellDerivation   # 1080p
    manim -pql maxwell_tensor_proof.py MaxwellDerivation   # preview
"""

from manim import *

config.background_color = "#0d0d1a"

# ── palette shortcuts ────────────────────────────────────────────────────────
TC  = BLUE_C       # title color
HL  = GOLD_A       # highlight
RC  = GREEN_C      # result color
LG  = LIGHT_GRAY


def sr(mob, color=BLUE_D, buff=0.2):
    """Thin surrounding rectangle."""
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.1,
                                stroke_width=1.5)


# ════════════════════════════════════════════════════════════════════════════
class MaxwellDerivation(Scene):
    """All 11 sections rendered as one continuous video."""

    def construct(self):
        self.s01_title()
        self.s02_motivation()
        self.s03_tensor_def()
        self.s04_matrix()
        self.s05_first_eq()
        self.s06_gauss_e()
        self.s07_ampere()
        self.s08_bianchi()
        self.s09_gauss_b()
        self.s10_faraday()
        self.s11_summary()

    # ── helpers ──────────────────────────────────────────────────────────────

    def _heading(self, text, color=TC):
        h = Text(text, font_size=36, color=color, weight=BOLD)
        h.to_edge(UP, buff=0.35)
        return h

    def _clear(self, *mobs):
        self.play(FadeOut(VGroup(*mobs)))

    # ── 01 Title ─────────────────────────────────────────────────────────────

    def s01_title(self):
        title = Text("Maxwell's Equations", font_size=58, color=BLUE_C, weight=BOLD)
        sub   = Text("Derived from the Electromagnetic Field Tensor",
                     font_size=30, color=LG)
        note  = Text("A complete covariant derivation in special relativity",
                     font_size=22, color=GRAY)
        grp   = VGroup(title, sub, note).arrange(DOWN, buff=0.55).move_to(ORIGIN)

        rl = Line(LEFT*6, RIGHT*6, color=BLUE_D, stroke_width=1).next_to(sub, UP, buff=0.3)
        rb = Line(LEFT*6, RIGHT*6, color=BLUE_D, stroke_width=1).next_to(sub, DOWN, buff=0.3)

        self.play(Write(title, run_time=1.4))
        self.play(Create(rl), Create(rb), FadeIn(sub, shift=UP*0.3))
        self.play(FadeIn(note, shift=UP*0.2))
        self.wait(2)
        self._clear(grp, rl, rb)

    # ── 02 Motivation ────────────────────────────────────────────────────────

    def s02_motivation(self):
        head = self._heading("Why a Tensor?")

        e   = MathTex(r"\mathbf{E}", font_size=54, color=BLUE_C)
        ar1 = MathTex(r"\longrightarrow", font_size=38, color=LG)
        b   = MathTex(r"\mathbf{B}", font_size=54, color=GREEN_C)
        ar2 = MathTex(r"\longrightarrow", font_size=38, color=LG)
        f   = MathTex(r"F^{\mu\nu}", font_size=54, color=GOLD_A)
        row = VGroup(e, ar1, b, ar2, f).arrange(RIGHT, buff=0.6)
        row.next_to(head, DOWN, buff=0.55)

        cap = Tex(
            r"Under Lorentz boosts $\mathbf{E}$ and $\mathbf{B}$ mix.\\",
            r"They are two faces of a single antisymmetric rank-2 tensor.",
            font_size=28, color=LG).next_to(row, DOWN, buff=0.6)

        lor = MathTex(
            r"F'^{\mu\nu}=\Lambda^\mu{}_\alpha\,\Lambda^\nu{}_\beta\,F^{\alpha\beta}",
            font_size=34, color=YELLOW_B).next_to(cap, DOWN, buff=0.45)

        self.play(Write(head))
        self.play(LaggedStart(*[Write(m) for m in row], lag_ratio=0.25))
        self.play(Write(cap, run_time=2))
        self.play(Write(lor))
        self.wait(2)
        self._clear(head, row, cap, lor)

    # ── 03 Tensor definition ─────────────────────────────────────────────────

    def s03_tensor_def(self):
        head = self._heading(r"The Field Tensor  $F^{\mu\nu}$")

        anti = MathTex(r"F^{\mu\nu}=-F^{\nu\mu}", font_size=46, color=HL)
        anti.next_to(head, DOWN, buff=0.5)
        albl = Text("antisymmetric  ⟹  6 independent components",
                    font_size=22, color=YELLOW_B).next_to(anti, DOWN, buff=0.3)

        idx = MathTex(
            r"\mu,\nu\in\{0,1,2,3\}\equiv(ct,\,x,\,y,\,z)",
            font_size=30, color=LG).next_to(albl, DOWN, buff=0.45)

        met = MathTex(
            r"g_{\mu\nu}=\operatorname{diag}(+1,-1,-1,-1)",
            font_size=30, color=BLUE_A).next_to(idx, DOWN, buff=0.4)

        pot = MathTex(
            r"F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu",
            font_size=36, color=TEAL_B).next_to(met, DOWN, buff=0.45)
        plbl = Text("derived from the 4-potential  Aμ",
                    font_size=22, color=TEAL_A).next_to(pot, DOWN, buff=0.2)

        self.play(Write(head))
        self.play(Write(anti))
        self.play(FadeIn(albl, shift=UP*0.2))
        self.play(Write(idx))
        self.play(Write(met))
        self.play(Write(pot))
        self.play(FadeIn(plbl, shift=UP*0.2))
        self.wait(2.5)
        self._clear(head, anti, albl, idx, met, pot, plbl)

    # ── 04 Matrix components ─────────────────────────────────────────────────

    def s04_matrix(self):
        head = self._heading(r"Components of  $F^{\mu\nu}$")

        mat = MathTex(
            r"F^{\mu\nu}=\begin{pmatrix}"
            r"0&-E_x/c&-E_y/c&-E_z/c\\"
            r"E_x/c&0&-B_z&B_y\\"
            r"E_y/c&B_z&0&-B_x\\"
            r"E_z/c&-B_y&B_x&0"
            r"\end{pmatrix}",
            font_size=32).next_to(head, DOWN, buff=0.4)

        be = Brace(mat, LEFT,  color=BLUE_C)
        bb = Brace(mat, RIGHT, color=GREEN_C)
        te = MathTex(r"\mathbf{E}", font_size=28, color=BLUE_C)
        tb = MathTex(r"\mathbf{B}", font_size=28, color=GREEN_C)
        be.put_at_tip(te)
        bb.put_at_tip(tb)

        cov = MathTex(
            r"F_{\mu\nu}=g_{\mu\alpha}g_{\nu\beta}F^{\alpha\beta}"
            r"\;\Rightarrow\;E_i\to -E_i",
            font_size=26, color=YELLOW_B).next_to(mat, DOWN, buff=0.45)

        self.play(Write(head))
        self.play(Write(mat, run_time=2.5))
        self.play(Create(be), FadeIn(te), Create(bb), FadeIn(tb))
        self.play(Write(cov))
        self.wait(2.5)
        self._clear(head, mat, be, te, bb, tb, cov)

    # ── 05 First tensor equation ─────────────────────────────────────────────

    def s05_first_eq(self):
        head = self._heading("Inhomogeneous Equation")

        eq  = MathTex(r"\partial_\nu F^{\mu\nu}=\mu_0 J^\mu",
                      font_size=56, color=HL)
        eq.next_to(head, DOWN, buff=0.5)
        box = sr(eq, color=GOLD, buff=0.25)

        jmu = MathTex(r"J^\mu=(c\rho,\;J_x,\;J_y,\;J_z)",
                      font_size=32, color=LG).next_to(eq, DOWN, buff=0.6)

        exp = Tex(r"Expanding over $\mu=0,1,2,3$ gives \textbf{two} Maxwell equations.",
                  font_size=28, color=LG).next_to(jmu, DOWN, buff=0.4)

        m0  = MathTex(r"\mu=0", font_size=30, color=BLUE_C)
        m1  = MathTex(r"\mu=1,2,3", font_size=30, color=GREEN_C)
        VGroup(m0, m1).arrange(RIGHT, buff=3).next_to(exp, DOWN, buff=0.4)

        l0  = Text("Gauss's Law",      font_size=22, color=BLUE_A ).next_to(m0, DOWN, buff=0.2)
        l1  = Text("Ampère–Maxwell",   font_size=22, color=GREEN_A).next_to(m1, DOWN, buff=0.2)

        self.play(Write(head))
        self.play(Write(eq, run_time=1.5))
        self.play(Create(box))
        self.play(Write(jmu))
        self.play(FadeIn(exp, shift=UP*0.2))
        self.play(FadeIn(m0), FadeIn(m1))
        self.play(FadeIn(l0), FadeIn(l1))
        self.wait(2.5)
        self._clear(head, eq, box, jmu, exp, m0, m1, l0, l1)

    # ── 06 Gauss's Law for E ─────────────────────────────────────────────────

    def s06_gauss_e(self):
        head = self._heading(r"Gauss's Law  ($\mu=0$)", color=BLUE_C)

        s1 = MathTex(r"\partial_\nu F^{0\nu}=\mu_0 J^0=\mu_0 c\rho",          font_size=32)
        s2 = MathTex(r"\partial_1 F^{01}+\partial_2 F^{02}+\partial_3 F^{03}=\mu_0 c\rho",
                     font_size=30)
        s3 = MathTex(r"\frac{\partial}{\partial x}\!\left(\frac{-E_x}{c}\right)"
                     r"+\frac{\partial}{\partial y}\!\left(\frac{-E_y}{c}\right)"
                     r"+\frac{\partial}{\partial z}\!\left(\frac{-E_z}{c}\right)=\mu_0 c\rho",
                     font_size=26)
        s4 = MathTex(r"-\frac{1}{c}\Bigl(\partial_x E_x+\partial_y E_y+\partial_z E_z\Bigr)"
                     r"=\mu_0 c\rho", font_size=30)
        res = MathTex(r"\nabla\cdot\mathbf{E}=\frac{\rho}{\varepsilon_0}",
                      font_size=50, color=RC)
        note = MathTex(r"\bigl(c^2=\tfrac{1}{\mu_0\varepsilon_0}\bigr)",
                       font_size=24, color=YELLOW_B)

        steps = VGroup(s1, s2, s3, s4).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        steps.next_to(head, DOWN, buff=0.38).shift(LEFT*0.4)
        res.next_to(steps, DOWN, buff=0.45)
        note.next_to(res, RIGHT, buff=0.4)
        rbox = sr(res, color=GREEN, buff=0.2)

        lbls = [
            Text("sum over ν, F⁰⁰=0",           font_size=20, color=YELLOW_A),
            Text("substitute F⁰ⁱ components",    font_size=20, color=YELLOW_A),
            Text("factor out −1/c",               font_size=20, color=YELLOW_A),
        ]
        for i, lb in enumerate(lbls):
            lb.next_to(steps[i+1], RIGHT, buff=0.25)

        self.play(Write(head))
        self.play(Write(s1))
        for i in range(1, 4):
            self.play(Write(steps[i]))
            self.play(FadeIn(lbls[i-1], shift=LEFT*0.2))
            self.wait(0.3)
        self.play(Write(res), FadeIn(note))
        self.play(Create(rbox))
        self.wait(2)
        self._clear(head, steps, res, rbox, note, *lbls)

    # ── 07 Ampère–Maxwell ────────────────────────────────────────────────────

    def s07_ampere(self):
        head = self._heading(r"Ampère–Maxwell Law  ($\mu=1$)", color=GREEN_C)

        s1 = MathTex(r"\partial_\nu F^{1\nu}=\mu_0 J^1=\mu_0 J_x",           font_size=30)
        s2 = MathTex(r"\partial_0 F^{10}+\partial_2 F^{12}+\partial_3 F^{13}=\mu_0 J_x",
                     font_size=28)
        s3 = MathTex(r"\frac{1}{c^2}\frac{\partial E_x}{\partial t}"
                     r"-\frac{\partial B_z}{\partial y}+\frac{\partial B_y}{\partial z}"
                     r"=\mu_0 J_x", font_size=28)
        s4 = MathTex(r"(\nabla\times\mathbf{B})_x"
                     r"=\mu_0 J_x+\mu_0\varepsilon_0\frac{\partial E_x}{\partial t}",
                     font_size=28, color=YELLOW_B)
        nt  = Tex(r"(repeat for $\mu=2,3$ $\Rightarrow$ $y$ and $z$ components)",
                  font_size=24, color=YELLOW_A)
        res = MathTex(r"\nabla\times\mathbf{B}="
                      r"\mu_0\mathbf{J}+\mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}",
                      font_size=42, color=RC)

        steps = VGroup(s1, s2, s3, s4).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        steps.next_to(head, DOWN, buff=0.38).shift(LEFT*0.3)
        nt.next_to(steps, DOWN, buff=0.3)
        res.next_to(nt, DOWN, buff=0.35)
        rbox = sr(res, color=GREEN, buff=0.2)

        self.play(Write(head))
        for s in steps:
            self.play(Write(s, run_time=0.9))
            self.wait(0.25)
        self.play(FadeIn(nt, shift=UP*0.2))
        self.play(Write(res))
        self.play(Create(rbox))
        self.wait(2)
        self._clear(head, steps, nt, res, rbox)

    # ── 08 Bianchi identity ──────────────────────────────────────────────────

    def s08_bianchi(self):
        head = self._heading("Homogeneous Equation — Bianchi Identity")

        bi  = MathTex(r"\partial_\lambda F_{\mu\nu}"
                      r"+\partial_\mu F_{\nu\lambda}"
                      r"+\partial_\nu F_{\lambda\mu}=0",
                      font_size=44, color=HL)
        bi.next_to(head, DOWN, buff=0.5)
        bib = sr(bi, color=GOLD, buff=0.22)

        sh  = MathTex(r"\partial_{[\lambda}F_{\mu\nu]}=0",
                      font_size=36, color=TEAL_B).next_to(bi, DOWN, buff=0.4)

        why = Tex(
            r"\textbf{Why?}\quad$F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$"
            r"\ and partial derivatives commute:\\[4pt]"
            r"$\partial_{[\lambda}\partial_{\mu]}A_\nu=0$",
            font_size=28, color=LG).next_to(sh, DOWN, buff=0.45)

        exp = Tex(
            r"Choose independent index triples $(\lambda,\mu,\nu)$"
            r" to recover \textbf{two} more Maxwell equations.",
            font_size=26, color=YELLOW_A).next_to(why, DOWN, buff=0.4)

        self.play(Write(head))
        self.play(Write(bi, run_time=2))
        self.play(Create(bib))
        self.play(Write(sh))
        self.play(Write(why, run_time=2))
        self.play(FadeIn(exp, shift=UP*0.2))
        self.wait(2.5)
        self._clear(head, bi, bib, sh, why, exp)

    # ── 09 Gauss's Law for B ─────────────────────────────────────────────────

    def s09_gauss_b(self):
        head = self._heading(r"Gauss's Law for Magnetism  $(1,2,3)$", color=TEAL_B)

        tri = MathTex(r"(\lambda,\mu,\nu)=(1,2,3)",
                      font_size=32, color=YELLOW_B).next_to(head, DOWN, buff=0.4)

        s1  = MathTex(r"\partial_1 F_{23}+\partial_2 F_{31}+\partial_3 F_{12}=0",
                      font_size=32)
        s2  = MathTex(r"F_{23}=-B_x,\quad F_{31}=-B_y,\quad F_{12}=-B_z",
                      font_size=28, color=BLUE_A)
        s3  = MathTex(r"\frac{\partial(-B_x)}{\partial x}"
                      r"+\frac{\partial(-B_y)}{\partial y}"
                      r"+\frac{\partial(-B_z)}{\partial z}=0", font_size=30)
        res = MathTex(r"\nabla\cdot\mathbf{B}=0", font_size=56, color=RC)
        interp = Tex(r"There are \textbf{no magnetic monopoles}.",
                     font_size=30, color=LG)

        steps = VGroup(s1, s2, s3).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        steps.next_to(tri, DOWN, buff=0.38).shift(LEFT*0.4)
        res.next_to(steps, DOWN, buff=0.45)
        interp.next_to(res, DOWN, buff=0.28)
        rbox = sr(res, color=GREEN, buff=0.2)

        self.play(Write(head))
        self.play(Write(tri))
        for s in steps:
            self.play(Write(s)); self.wait(0.35)
        self.play(Write(res))
        self.play(Create(rbox))
        self.play(FadeIn(interp, shift=UP*0.2))
        self.wait(2.5)
        self._clear(head, tri, steps, res, rbox, interp)

    # ── 10 Faraday's Law ─────────────────────────────────────────────────────

    def s10_faraday(self):
        head = self._heading(r"Faraday's Law  $(0,1,2)$", color=MAROON_A)

        tri = MathTex(r"(\lambda,\mu,\nu)=(0,1,2)",
                      font_size=32, color=YELLOW_B).next_to(head, DOWN, buff=0.4)

        s1  = MathTex(r"\partial_0 F_{12}+\partial_1 F_{20}+\partial_2 F_{01}=0",
                      font_size=30)
        s2  = MathTex(r"F_{12}=-B_z,\quad F_{20}=E_y/c,\quad F_{01}=-E_x/c",
                      font_size=26, color=BLUE_A)
        s3  = MathTex(r"\frac{1}{c}\frac{\partial(-B_z)}{\partial t}"
                      r"+\frac{\partial(E_y/c)}{\partial x}"
                      r"+\frac{\partial(-E_x/c)}{\partial y}=0", font_size=26)
        s4  = MathTex(r"(\nabla\times\mathbf{E})_z=\frac{\partial B_z}{\partial t}",
                      font_size=30, color=YELLOW_B)
        nt  = Tex(r"Repeating for $(0,2,3)$ and $(0,3,1)$ gives $x$ and $y$ components.",
                  font_size=24, color=YELLOW_A)
        res = MathTex(r"\nabla\times\mathbf{E}=-\frac{\partial\mathbf{B}}{\partial t}",
                      font_size=50, color=RC)

        steps = VGroup(s1, s2, s3, s4).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        steps.next_to(tri, DOWN, buff=0.36).shift(LEFT*0.3)
        nt.next_to(steps, DOWN, buff=0.28)
        res.next_to(nt, DOWN, buff=0.35)
        rbox = sr(res, color=GREEN, buff=0.2)

        self.play(Write(head))
        self.play(Write(tri))
        for s in steps:
            self.play(Write(s, run_time=0.9)); self.wait(0.25)
        self.play(FadeIn(nt, shift=UP*0.2))
        self.play(Write(res))
        self.play(Create(rbox))
        self.wait(2.5)
        self._clear(head, tri, steps, nt, res, rbox)

    # ── 11 Grand Summary ─────────────────────────────────────────────────────

    def s11_summary(self):
        head = self._heading("The Complete Picture", color=GOLD_A)

        # top row — two tensor equations
        eq1 = MathTex(r"\partial_\nu F^{\mu\nu}=\mu_0 J^\mu",
                      font_size=36, color=HL)
        eq2 = MathTex(r"\partial_{[\lambda}F_{\mu\nu]}=0",
                      font_size=36, color=TEAL_B)
        top = VGroup(eq1, eq2).arrange(RIGHT, buff=2.0)
        top.next_to(head, DOWN, buff=0.45)
        b1  = sr(eq1, color=GOLD, buff=0.15)
        b2  = sr(eq2, color=TEAL, buff=0.15)

        # arrows
        a1  = Arrow(eq1.get_bottom(), eq1.get_bottom()+DOWN*0.7, color=GOLD,   buff=0, stroke_width=2)
        a2  = Arrow(eq2.get_bottom(), eq2.get_bottom()+DOWN*0.7, color=TEAL,   buff=0, stroke_width=2)

        # four Maxwell equations
        ge  = MathTex(r"\nabla\cdot\mathbf{E}=\dfrac{\rho}{\varepsilon_0}",
                      font_size=28, color=BLUE_C)
        am  = MathTex(r"\nabla\times\mathbf{B}=\mu_0\mathbf{J}"
                      r"+\mu_0\varepsilon_0\dfrac{\partial\mathbf{E}}{\partial t}",
                      font_size=24, color=GREEN_C)
        gb  = MathTex(r"\nabla\cdot\mathbf{B}=0",
                      font_size=28, color=TEAL_C)
        fa  = MathTex(r"\nabla\times\mathbf{E}=-\dfrac{\partial\mathbf{B}}{\partial t}",
                      font_size=28, color=MAROON_A)

        left_col  = VGroup(ge, am).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        right_col = VGroup(gb, fa).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        left_col .next_to(a1, DOWN, buff=0.08).shift(LEFT*0.4)
        right_col.next_to(a2, DOWN, buff=0.08).shift(RIGHT*0.4)

        boxes = VGroup(
            sr(ge, color=BLUE,     buff=0.12),
            sr(am, color=GREEN,    buff=0.12),
            sr(gb, color=TEAL,     buff=0.12),
            sr(fa, color=MAROON_A, buff=0.12),
        )

        names = [
            Text("I.  Gauss (E)",      font_size=20, color=BLUE_A ),
            Text("II. Ampère–Maxwell", font_size=20, color=GREEN_A),
            Text("III. Gauss (B)",     font_size=20, color=TEAL_A ),
            Text("IV. Faraday",        font_size=20, color=MAROON_A),
        ]
        for nm, eq in zip(names, [ge, am, gb, fa]):
            nm.next_to(eq, RIGHT, buff=0.2)

        footer = Tex(
            r"\textit{Two tensor equations encode all of classical electromagnetism"
            r" — manifestly Lorentz covariant.}",
            font_size=21, color=LG).to_edge(DOWN, buff=0.32)

        # animate
        self.play(Write(head))
        self.play(Write(eq1), Write(eq2))
        self.play(Create(b1), Create(b2))
        self.play(GrowArrow(a1), GrowArrow(a2))
        self.play(LaggedStart(Write(ge), Write(am), Write(gb), Write(fa), lag_ratio=0.25))
        self.play(*[Create(b) for b in boxes])
        self.play(LaggedStart(*[FadeIn(n, shift=LEFT*0.15) for n in names], lag_ratio=0.2))
        self.play(FadeIn(footer, shift=UP*0.2))
        self.wait(2.5)

        # final highlight sweep
        self.play(*[Indicate(eq, color=YELLOW, scale_factor=1.12)
                    for eq in [ge, am, gb, fa]], run_time=2)
        self.wait(2)
