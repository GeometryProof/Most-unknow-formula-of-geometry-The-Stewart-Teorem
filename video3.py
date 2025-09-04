from manim import (
    Scene, Text, MathTex, Tex, Polygon, Line, Dot, Brace, VGroup,
    Create, Write, FadeIn, FadeOut, Indicate, DashedLine, Transform,
    LaggedStart, Circumscribe, UP, DOWN, LEFT, RIGHT,
    BLUE, YELLOW, RED, GREEN, Angle, ReplacementTransform
)
import numpy as np

class StewartTheoremComprehensive(Scene):
    def construct(self):
        # Set a background color - a dark slate grey for a modern look
        self.camera.background_color = "#2c3e50"
        Text.set_default(font_size=40)
        MathTex.set_default(font_size=40)
        # --- SCENE 1: INTRODUCTION ---
        self.geo_group = self.get_triangle_setup().shift(RIGHT * 3.5)
        self.play(Create(self.geo_group))
        self.wait(1)
        self.introduce_theorem()
        
        # --- SCENE 2: PYTHAGOREAN PROOF ---
        self.pythagorean_proof()

        # --- SCENE 3: TRIGONOMETRIC PROOF ---
        self.trigonometric_proof()

        # --- SCENE 4: APPLICATION - MEDIAN ---
        self.application_median()

        # --- SCENE 5: APPLICATION - ANGLE BISECTOR ---
        self.application_angle_bisector()

        # Final fade out
        self.wait(2)
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not None])

    def introduce_theorem(self):
        """Scene 1: Introduce Stewart's Theorem with geometry and statement."""
        title = Text("Stewart's Theorem", font_size=48).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Geometry on the left
        # self.play(Create(geo_group)) # Already on screen
        self.wait(1)

        # Theorem on the right
        theorem_group = VGroup(
            Text("Stewart's Theorem states:", font_size=32),
            MathTex(r"b^2 m + c^2 n = a(d^2 + mn)")
        ).arrange(DOWN, buff=0.5).to_edge(LEFT, buff=1.5)
        
        self.play(Write(theorem_group))
        self.wait(3)
        
        self.play(FadeOut(title, theorem_group))
        self.wait(1)

    def pythagorean_proof(self):
        """Scene 2: Prove the theorem using Pythagorean relations."""
        title = Text("Pythagorean Proof", font_size=40).to_edge(UP)
        self.play(Write(title))

        # Geometry on the left
        # geo_group is now self.geo_group
        triangle, labels, cevian, side_labels, m_brace, n_brace, m_label, n_label = self.geo_group
        A, B, C = triangle.get_vertices()
        D = cevian.get_end()
        
        # Add altitude for the proof
        H = np.array([C[0], A[1], 0]) 

        altitude = DashedLine(C, H, color=RED)
        h_label = MathTex("h").next_to(altitude, RIGHT, buff=0.1)
        x_brace = Brace(Line(H, D), direction=DOWN, buff=0.1)
        x_label = x_brace.get_tex("x")
        
        pythagorean_proof_objects = VGroup(altitude, h_label, x_brace, x_label)
        
        self.play(Create(pythagorean_proof_objects))
        self.wait(1)

        # Algebra on the right
        algebra_group = VGroup()
        
        # Step 1: 3 Pythagorean relations
        eq1 = MathTex(r"c^2 = h^2 + (n-x)^2").to_edge(LEFT, buff=1.5).shift(UP*2)
        exp1 = Text("In ΔAHC", font_size=24).next_to(eq1, UP, aligned_edge=LEFT)
        self.play(Write(VGroup(eq1, exp1)))
        algebra_group.add(eq1, exp1)
        self.wait(1)

        eq2 = MathTex(r"b^2 = h^2 + (m+x)^2").next_to(eq1, DOWN, buff=0.5, aligned_edge=LEFT)
        exp2 = Text("In ΔBHC", font_size=24).next_to(eq2, UP, aligned_edge=LEFT)
        self.play(Write(VGroup(eq2, exp2)))
        algebra_group.add(eq2, exp2)
        self.wait(1)

        eq3 = MathTex(r"d^2 = h^2 + x^2").next_to(eq2, DOWN, buff=0.5, aligned_edge=LEFT)
        exp3 = Text("In ΔDHC", font_size=24).next_to(eq3, UP, aligned_edge=LEFT)
        self.play(Write(VGroup(eq3, exp3)))
        algebra_group.add(eq3, exp3)
        self.wait(2)

        # Step 2: Expand and substitute
        exp4 = Text("Expand and substitute h² from the 3rd eq into the first two:", font_size=24).next_to(algebra_group, DOWN*4, buff=0.5).to_edge(LEFT, buff=1.5)
        eq1_exp = MathTex(r"c^2 = (d^2 - x^2) + n^2 - 2nx + x^2").move_to(eq1, aligned_edge=LEFT)
        eq2_exp = MathTex(r"b^2 = (d^2 - x^2) + m^2 + 2mx + x^2").move_to(eq2, aligned_edge=LEFT)
        self.play(Write(exp4), Transform(eq1, eq1_exp), Transform(eq2, eq2_exp), FadeOut(eq3, exp3))
        self.wait(2)
        
        eq1_simp = MathTex(r"c^2 = d^2 + n^2 - 2nx").move_to(eq1, aligned_edge=LEFT)
        eq2_simp = MathTex(r"b^2 = d^2 + m^2 + 2mx").move_to(eq2, aligned_edge=LEFT)
        self.play(Transform(eq1, eq1_simp), Transform(eq2, eq2_simp))
        self.wait(2)

        # Step 3: Multiply and add
        exp5 = Text("Multiply by m and n respectively, then add:", font_size=24).move_to(exp4)
        eq1_mult = MathTex(r"c^2 m = d^2 m + n^2 m - 2mnx").move_to(eq1, aligned_edge=LEFT)
        eq2_mult = MathTex(r"b^2 n = d^2 n + m^2 n + 2mnx").move_to(eq2, aligned_edge=LEFT)
        self.play(ReplacementTransform(exp4, exp5), Transform(eq1, eq1_mult), Transform(eq2, eq2_mult))
        self.wait(2)

        sum_eq = MathTex(r"b^2 n + c^2 m = d^2(m+n) + mn(m+n)").next_to(eq2, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(sum_eq))
        self.wait(2)

        # Final Step
        final_eq = MathTex(r"b^2 n + c^2 m = a(d^2 + mn)").move_to(sum_eq, aligned_edge=LEFT)
        exp_final = Text("Since m+n=a", font_size=24).next_to(final_eq, UP, aligned_edge=LEFT)
        self.play(Transform(sum_eq, final_eq), Write(exp_final))
        self.play(Circumscribe(final_eq, color=GREEN))
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not self.geo_group])
        self.wait(1)

    def trigonometric_proof(self):
        """Scene 3: Prove the theorem using the Law of Cosines."""
        title = Text("Trigonometric Proof", font_size=40).to_edge(UP)
        self.play(Write(title))

        # Geometry
        # geo_group is now self.geo_group
        triangle, labels, cevian, side_labels, m_brace, n_brace, m_label, n_label = self.geo_group
        A, B, C = triangle.get_vertices()
        D = cevian.get_end()
        
        # Angles
        theta1 = Angle(Line(D, A), Line(D, C), radius=0.5, color=YELLOW)
        theta2 = Angle(Line(D, C), Line(D, B), radius=0.5, color=RED)
        theta1_label = MathTex(r"\theta").next_to(theta1, UP, buff=0.1)
        theta2_label = MathTex(r"180^\circ - \theta").next_to(theta2, UP, buff=0.1)

        trig_proof_objects = VGroup(theta1, theta2, theta1_label, theta2_label)
        self.play(Create(trig_proof_objects))
        self.wait(1)

        # Algebra
        # Step 1: Law of Cosines
        exp1 = Text("Apply Law of Cosines to ΔADC and ΔBDC:", font_size=24).to_edge(LEFT, buff=1.5).shift(UP*2.5)
        eq1 = MathTex(r"c^2 = d^2 + n^2 - 2dn \cos\theta").next_to(exp1, DOWN, aligned_edge=LEFT)
        eq2 = MathTex(r"b^2 = d^2 + m^2 - 2dm \cos(180^\circ - \theta)").next_to(eq1, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(exp1), Write(eq1), Write(eq2))
        self.wait(2)

        # Step 2: Simplify cos
        exp2 = Text("Using cos(180-θ) = -cos(θ):", font_size=24).move_to(exp1)
        eq2_simp = MathTex(r"b^2 = d^2 + m^2 + 2dm \cos\theta").move_to(eq2, aligned_edge=LEFT)
        self.play(ReplacementTransform(exp1, exp2), Transform(eq2, eq2_simp))
        self.wait(2)

        # Step 3: Isolate cos(theta) and eliminate
        exp3 = Text("Multiply first by m, second by n, then add to eliminate θ:", font_size=24).move_to(exp2)
        eq1_mult = MathTex(r"c^2 m = d^2 m + n^2 m - 2dmn \cos\theta").move_to(eq1, aligned_edge=LEFT)
        eq2_mult = MathTex(r"b^2 n = d^2 n + m^2 n + 2dmn \cos\theta").move_to(eq2, aligned_edge=LEFT)
        self.play(ReplacementTransform(exp2, exp3), Transform(eq1, eq1_mult), Transform(eq2, eq2_mult))
        self.wait(2)

        sum_eq = MathTex(r"c^2 m + b^2 n = d^2(m+n) + mn(m+n)").next_to(eq2, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(sum_eq))
        self.wait(2)

        # Final Step
        final_eq = MathTex(r"b^2 n + c^2 m = a(d^2 + mn)").move_to(sum_eq, aligned_edge=LEFT)
        exp_final = Text("Since m+n=a", font_size=24).next_to(final_eq, UP, aligned_edge=LEFT)
        self.play(Transform(sum_eq, final_eq), Write(exp_final))
        self.play(Circumscribe(final_eq, color=GREEN))
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not self.geo_group])
        self.wait(1)

    def application_median(self):
        """Scene 4: Application to find the length of a median."""
        title = Text("Application: Length of a Median", font_size=40).to_edge(UP)
        self.play(Write(title))

        # We need to recreate the geometry for the median case
        self.play(FadeOut(self.geo_group))
        self.geo_group = self.get_triangle_setup(cevian_frac=0.5).shift(RIGHT * 3.5)
        self.play(Create(self.geo_group))
        self.wait(1)

        # Algebra
        stewart_eq = MathTex(r"b^2 m + c^2 n = a(d^2 + mn)").to_edge(LEFT, buff=1.5).shift(UP*2)
        self.play(Write(stewart_eq))
        
        # Step 1: Conditions for a median
        exp1 = Text("For a median, the cevian connects to the midpoint.", font_size=24).next_to(stewart_eq, DOWN, buff=1, aligned_edge=LEFT)
        conds = MathTex(r"d \to m_a, \quad n = m = \frac{a}{2}").next_to(exp1, DOWN, aligned_edge=LEFT)
        self.play(Write(exp1), Write(conds))
        self.wait(2)

        # Step 2: Substitution
        exp2 = Text("Substitute these into Stewart's Theorem:", font_size=24).move_to(exp1)
        sub_eq = MathTex(r"b^2\left(\frac{a}{2}\right) + c^2\left(\frac{a}{2}\right) = a\left(m_a^2 + \left(\frac{a}{2}\right)^2\right)").next_to(conds, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(ReplacementTransform(exp1, exp2), Write(sub_eq))
        self.wait(2)

        # Step 3: Simplify
        exp3 = Text("Simplify the expression:", font_size=24).move_to(exp2)
        simp1 = MathTex(r"\frac{a}{2}(b^2 + c^2) = a\left(m_a^2 + \frac{a^2}{4}\right)").move_to(sub_eq, aligned_edge=LEFT)
        self.play(ReplacementTransform(exp2, exp3), Transform(sub_eq, simp1))
        self.wait(2)
        
        simp2 = MathTex(r"b^2 + c^2 = 2m_a^2 + \frac{a^2}{2}").move_to(simp1, aligned_edge=LEFT)
        self.play(Transform(sub_eq, simp2))
        self.wait(2)

        # Final formula (Apollonius's Theorem)
        exp_final = Text("This gives Apollonius's Theorem:", font_size=24).move_to(exp3)
        final_eq = MathTex(r"m_a^2 = \frac{2b^2 + 2c^2 - a^2}{4}").next_to(sub_eq, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(ReplacementTransform(exp3, exp_final), Write(final_eq))
        self.play(Circumscribe(final_eq, color=YELLOW))
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not self.geo_group])
        self.wait(1)

    def application_angle_bisector(self):
        """Scene 5: Application to find the length of an angle bisector."""
        title = Text("Application: Length of an Angle Bisector", font_size=40).to_edge(UP)
        self.play(Write(title))

        # We need to recreate the geometry for this case
        self.play(FadeOut(self.geo_group))
        self.geo_group = self.get_triangle_setup().shift(RIGHT * 3.5)
        self.play(Create(self.geo_group))
        self.wait(1)

        # Algebra
        stewart_eq = MathTex(r"b^2 m + c^2 n = a(d^2 + mn)").to_edge(LEFT, buff=1.5).shift(UP*2.5)
        self.play(Write(stewart_eq))

        # Step 1: Angle Bisector Theorem
        exp1 = Text("By the Angle Bisector Theorem:", font_size=24).next_to(stewart_eq, DOWN, buff=0.5, aligned_edge=LEFT)
        abt_eq = MathTex(r"\frac{n}{c} = \frac{m}{b} \implies bn = cm").next_to(exp1, DOWN, aligned_edge=LEFT)
        self.play(Write(exp1), Write(abt_eq))
        self.wait(2)

        # Step 2: Express m and n
        exp2 = Text("Solving for m and n with m+n=a:", font_size=24).move_to(exp1)
        m_eq = MathTex(r"m = \frac{ab}{b+c}").next_to(abt_eq, DOWN, aligned_edge=LEFT)
        n_eq = MathTex(r"n = \frac{ac}{b+c}").next_to(m_eq, RIGHT, buff=0.5)
        self.play(ReplacementTransform(exp1, exp2), Write(VGroup(m_eq, n_eq)))
        self.wait(2)

        # Step 3: Substitute into Stewart's
        exp3 = Text("Substitute m and n into Stewart's:", font_size=24).move_to(exp2)
        sub_eq = MathTex(r"b^2\left(\frac{ac}{b+c}\right) + c^2\left(\frac{ab}{b+c}\right) = a(d^2 + mn)").next_to(m_eq, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(ReplacementTransform(exp2, exp3), Write(sub_eq))
        self.wait(2)

        # Step 4: Simplify
        exp4 = Text("Simplify the expression:", font_size=24).move_to(exp3)
        simp1 = MathTex(r"\frac{abc(b+c)}{b+c} = a(d^2 + mn)").move_to(sub_eq, aligned_edge=LEFT)
        self.play(ReplacementTransform(exp3, exp4), Transform(sub_eq, simp1))
        self.wait(2)

        simp2 = MathTex(r"bc = d^2 + mn").move_to(simp1, aligned_edge=LEFT)
        self.play(Transform(sub_eq, simp2))
        self.wait(2)

        # Final formula
        final_eq = MathTex(r"d^2 = bc - mn").next_to(sub_eq, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(final_eq))
        self.play(Circumscribe(final_eq, color=GREEN))
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not self.geo_group])
        self.wait(1)

    def get_triangle_setup(self, cevian_frac=0.4):
        """Helper to create the basic triangle, cevian, and labels."""
        triangle = Polygon([-3, -1, 0], [3, -1, 0], [0, 2, 0], color=BLUE)
        A, B, C = triangle.get_vertices()

        labels = VGroup(
            Tex("A").next_to(A, DOWN + LEFT, buff=0.1),
            Tex("B").next_to(B, DOWN + RIGHT, buff=0.1),
            Tex("C").next_to(C, UP, buff=0.1)
        )

        D = A + cevian_frac * (B - A)
        cevian = Line(C, D, color=YELLOW)
        
        side_labels = VGroup(
            MathTex("c").next_to(Line(A, C).get_center(), LEFT, buff=0.1),
            MathTex("b").next_to(Line(B, C).get_center(), RIGHT, buff=0.1),
            MathTex("a").next_to(Line(A, B).get_center(), DOWN, buff=0.1),
            MathTex("d").next_to(cevian.get_center(), RIGHT, buff=0.1)
        )
        
        m_brace = Brace(Line(D, B), direction=DOWN, buff=0.1)
        n_brace = Brace(Line(A, D), direction=DOWN, buff=0.1)
        m_label = m_brace.get_tex("m")
        n_label = n_brace.get_tex("n")
        
        return VGroup(triangle, labels, cevian, side_labels, m_brace, n_brace, m_label, n_label)

# To render this scene, run the following in your terminal:
# manim -pql manim.py StewartTheoremComprehensive

