"""The section pictures (480 x 340) of Data Analysis Intermediate, Sections 2 to 10: COVERS[n](pic). Drawn with section_pics_lib.py by make_data_course2_pics.py."""
import section_pics_lib as sp

B, G, A, R, P, W, Y = sp.BLUE, sp.GREEN, sp.AMBER, sp.RED, sp.PURPLE, sp.WHITE, sp.GREY


def bar(p, s):
    p.rect(14, 280, 452, 44, A)
    p.text(240, 309, s, 20, True)


def c2(p):
    for g, (col, n, x) in enumerate(((B, 8, 30), (G, 5, 180), (P, 3, 330))):
        for k in range(n):
            p.circle(x + 18 + k % 4 * 28, 36 + k // 4 * 28, 10, col, 2)
        h = n * 17
        p.rect(x + 14, 252 - h, 92, h, col)
    p.line("M20 254H460", arrow=False)
    bar(p, "GROUP BY, HAVING, CASE")


def c3(p):
    p.circle(175, 105, 82, B)
    p.circle(305, 105, 82, G)
    p.text(140, 112, "trips", 20, True, True)
    p.text(334, 112, "stations", 16, True, True)
    p.circle(240, 88, 13, A)
    p.path("M240 101V138M240 122H252M240 134H252", stroke=A[1], sw=5)
    for r in range(3):
        for c in range(3):
            p.rect(120 + c * 80, 200 + r * 24, 80, 24, Y if r == 0 else B if c < 2 else G, 0, 2)
    bar(p, "JOIN ... ON, LEFT JOIN")


def c4(p):
    for k, s in enumerate((" harbour", "HARBOUR", "Harbor", "castle ")):
        p.rect(20, 28 + k * 56, 140, 44, R, 6, 2)
        p.text(90, 57 + k * 56, s, 19, False, True)
    p.poly([(186, 70), (290, 70), (252, 140), (252, 196), (224, 196), (224, 140)], A)
    p.line("M164 134H184")
    p.line("M270 164H314")
    for k, s in enumerate(("Harbour", "Castle")):
        p.rect(322, 100 + k * 56, 138, 44, G, 6, 2)
        p.text(384, 129 + k * 56, s, 19, True, True)
        p.tick(446, 100 + k * 56, 10)
    bar(p, "TRIM, LOWER, COALESCE")


def c5(p):
    for k in range(3):
        p.rect(20 + k * 62, 190 - k * 52, 62, 62 + k * 52, (B, G, P)[k])
        p.text(51 + k * 62, 222 - k * 52, str(k + 1), 24, True)
    p.line("M226 40V252H460", arrow=False)
    ys = [220, 190, 214, 160, 188, 130, 156, 92, 120, 60]
    p.path("M" + " L".join(f"{240 + k * 23} {y}" for k, y in enumerate(ys)), stroke=B[1], sw=2.5)
    p.path("M240 214C320 200 360 140 447 80", stroke=R[1], sw=5)
    bar(p, "WITH, RANK, LAG, OVER")


def c6(p):
    for k, h in enumerate((30, 96, 150, 120, 78, 46, 28, 16, 9)):
        p.rect(24 + k * 34, 176 - h, 34, h, B, 0, 2)
    p.line("M20 178H460", arrow=False)
    p.line("M34 226H76M186 226H290", arrow=False)
    p.rect(76, 204, 110, 44, G)
    p.line("M118 204V248", arrow=False, stroke=G[1])
    p.circle(430, 226, 10, R)
    p.text(430, 204, "?", 24, True)
    bar(p, "Median, quartiles, outliers")


def c7(p):
    p.rect(20, 24, 210, 170, Y)
    for r in range(6):
        for c in range(7):
            p.circle(42 + c * 28, 46 + r * 26, 8, (B, G, B, B, G)[(r * 7 + c * 3) % 5], 2)
    p.line("M240 108H296")
    p.rect(306, 60, 150, 96, W)
    for k in range(8):
        p.circle(330 + k % 4 * 34, 88 + k // 4 * 38, 11, (B, G, B, B, B, G, G, B)[k], 2)
    p.line("M100 232H380M100 220V244M380 220V244", arrow=False, stroke=P[1])
    p.circle(240, 232, 10, P)
    bar(p, "Sample, estimate, margin")


def c8(p):
    p.line("M40 20V252H460", arrow=False)
    for k in range(9):
        p.circle(80 + k * 17, 150 + k * 9 + (k % 3) * 8 - 6, 8, B, 2)
        p.circle(280 + k * 17, 46 + k * 9 + (k % 3) * 8 - 6, 8, A, 2)
    p.path("M70 236L440 50", stroke=R[1], sw=4, dash="10 7")
    bar(p, "Correlation is not cause")


def c9(p):
    for k, s in enumerate(("CSV", "App", "Till")):
        p.rect(16, 30 + k * 76, 76, 52, (B, G, P)[k])
        p.text(54, 62 + k * 76, s, 19, True)
        p.line(f"M96 {56 + k * 76}L142 {112 + k * 20}")
    p.rect(150, 92, 74, 80, A)
    p.text(187, 138, "ETL", 22, True)
    p.line("M230 132H262")
    for x, y in ((270, 26), (386, 26), (270, 206), (386, 206)):
        p.rect(x, y, 78, 44, G, 6, 2)
        p.line(f"M{x + 39} {y + 46 if y < 100 else y - 2}L{x + 39 + (20 if x < 300 else -20)} {104 if y < 100 else 164}", arrow=False)
    p.rect(300, 104, 134, 60, B)
    p.text(367, 141, "facts", 21, True)
    bar(p, "Extract, transform, load")


def c10(p):
    p.rect(24, 20, 190, 236, W)
    p.line("M44 200V80M44 200H196", arrow=False)
    p.path("M48 184L76 178L100 182L124 100L150 172L192 178", stroke=R[1], sw=4)
    p.rect(44, 38, 120, 16, B, 4, 2)
    p.rect(44, 218, 150, 12, Y, 4, 2)
    p.circle(140, 112, 34, ("none", A[1]), 6)
    p.path("M164 138L200 176", stroke=A[1], sw=9)
    p.rect(250, 60, 210, 150, A)
    p.rect(264, 74, 182, 122, W, 4, 2)
    p.text(355, 112, "Certificate", 21, True)
    p.text(355, 170, "★", 44, True, fill=A[1])
    bar(p, "Ask, query, test, report")


COVERS = {2: c2, 3: c3, 4: c4, 5: c5, 6: c6, 7: c7, 8: c8, 9: c9, 10: c10}
