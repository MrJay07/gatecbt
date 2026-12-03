# Worked-solution samples (for review before scaling to all years)

These samples show the format and depth planned for every question. In the app each one is labelled:

> **Worked solution — unofficial.** Prepared by an AI assistant to a subject-expert standard. The official GATE answer key decides the score. If this solution disagrees with the key, the disagreement is shown, never silently "corrected".

Every numerical result below was re-computed by a script. The *Key check* line compares the solution with the official key (`sources/pdf/keys/MN2026ANSKEY.pdf`, read from the page image).

---

## GATE 2026 · MN · Q.17 · MCQ · 1 mark · Mine Development (Explosives & initiation)

**Question (verbatim):** The best combination of explosive and initiation system for underwater blasting for rock breakage is
(A) ANFO and electric detonator (B) emulsion and non-electric detonator (C) HANFO and safety fuse (D) PETN and electronic detonator

**Concept.** Two things matter under water:
- The explosive must keep its strength while immersed in water.
- The initiation system must stay reliable and safe while submerged.

**Check each option**
- **ANFO:** ammonium nitrate dissolves in water, so ANFO has essentially no water resistance. ✗
- **HANFO + safety fuse:**
  - Heavy ANFO's water resistance is limited and depends on the emulsion fraction.
  - Safety fuse is unreliable when submerged, and it cannot give the precise inter-hole timing that a multi-hole blast needs. ✗
- **PETN:** a sensitive secondary high explosive used in detonating cord and boosters, not as the bulk charge for breaking rock. The pair is therefore not a practical rock-breaking combination. ✗
- **Emulsion + non-electric (shock-tube) detonators:**
  - Emulsion is a water-in-oil matrix. The continuous oil phase seals the oxidiser droplets, which gives it excellent water resistance. It is also denser than water, so it stays in water-filled holes.
  - Shock-tube detonators are sealed and immune to stray current, static and RF, and they still allow delay timing. ✓

**Answer: (B)**

*Key check:* official key **B** → agrees.

---

## GATE 2026 · MN · Q.29 · MSQ · 1 mark · Engineering Mathematics (Fourier series)

**Question (verbatim):** Which of the following statements about Fourier series is/are correct?
(A) The Fourier series of an even function contains only cosine terms (B) The Fourier series of an odd function contains only cosine terms (C) The Fourier series of an odd function contains only sine terms (D) The Fourier series of an even function contains only sine terms

**Working.** Over $(-L, L)$:
$$a_n=\frac1L\int_{-L}^{L}f(x)\cos\frac{n\pi x}{L}\,dx,\qquad b_n=\frac1L\int_{-L}^{L}f(x)\sin\frac{n\pi x}{L}\,dx$$
- **Even $f$:** $f\sin(\cdot)$ is odd, so every $b_n=0$. Only the constant and cosine terms remain. **(A) true, (D) false.**
- **Odd $f$:** $f\cos(\cdot)$ is odd, so $a_0=a_n=0$. Only sine terms remain. **(C) true, (B) false.**

**Answer: (A) and (C).** An MSQ scores only if exactly these two are chosen.

*Key check:* official key **A;C** → agrees.

---

## GATE 2026 · MN · Q.30 · NAT · 1 mark · Mine Surveying (Curves)

**Question (verbatim):** A circular curve having radius of curvature 1000 m is set out by connecting two straights with a deflection angle of 60°. The apex distance, in m, is ____. (rounded off to three decimal places)

**Concept.** The apex distance (also called the external distance) is the distance from the intersection point of the straights to the mid-point of the curve:
$$E = R\left(\sec\frac{\Delta}{2}-1\right)$$

**Working.** $E = 1000\,(\sec 30^\circ - 1) = 1000\,(1.154701 - 1) = 154.701\ \text{m}$

**Answer: 154.701 m**

**Common mistakes**
- Tangent length $R\tan30^\circ = 577.350$ m.
- Mid-ordinate $R(1-\cos30^\circ) = 133.975$ m.

*Key check:* official range **153.0 to 156.0** → agrees.

---

## GATE 2026 · MN · Q.33 · NAT · 1 mark · Mine Ventilation (Atkinson's equation)

**Question (verbatim):** In an underground mine, an airflow of 30 m³ s⁻¹ is delivered through a circular opening having a diameter of 5 m and a length of 500 m. Assuming that there is no change in the surface characteristics, the diameter of the opening, in m, required to double the quantity of airflow at same pressure loss is ____. (rounded off to two decimal places)

**Concept.** Atkinson's equation: $p = \dfrac{k\,C\,L\,Q^2}{A^3}$. For a circular airway, $C=\pi d$ and $A=\pi d^2/4$, so
$$p \propto \frac{d\,Q^2}{d^6} = \frac{Q^2}{d^5}\qquad(k,\ L \text{ unchanged})$$

**Working.** The pressure loss is the same, so $Q_1^2/d_1^5 = Q_2^2/d_2^5$:
$$d_2 = d_1\left(\frac{Q_2}{Q_1}\right)^{2/5} = 5\times 2^{0.4} = 5\times1.31951 = 6.598\ \text{m}$$

**Answer: 6.60 m**

**Common mistake:** assuming $p \propto Q^2/A^2$ (that is, $d^4$), which gives $5\sqrt2 = 7.07$ m.

*Key check:* official range **6.40 to 6.80** → agrees.

---

## GATE 2026 · MN · Q.50 · NAT · 2 marks · Mineral Economics (Depreciation)

**Question (verbatim):** A shovel costing (P) ₹ 20 crores has a salvage value (S) of ₹ 2 crores with a useful life (n) of 10 years. The annual depreciation is evaluated using declining balance method as given by Depreciation rate = 1 − (S/P)^{1/n}. The depreciated cost of the shovel, in crores, in its 2nd year is ₹ ____. (rounded off to two decimal place)

**Working.**
$$d = 1-(2/20)^{1/10} = 1-0.794328 = 0.205672$$

| Year | Opening book value | Depreciation $= d \times$ opening | Closing book value |
|---|---|---|---|
| 1 | 20.00000 | 4.11344 | 15.88656 |
| 2 | 15.88656 | **3.26742** | **12.61915** |

**Interpretation.** "Depreciated cost in its 2nd year" can be read in two ways:
- the depreciation charged during year 2: **₹ 3.27 crore**;
- the book value after two years of depreciation: $20(0.794328)^2$ = **₹ 12.62 crore**.

**Answer: 3.27 (depreciation charged in year 2), or 12.62 (book value at end of year 2).**

*Key check:* official key **3.10 to 3.40 OR 12.60 to 12.64** → agrees. The examiners accepted both readings, so either entry scores in the app.

---

## GATE 2026 · MN · Q.58 · NAT · 2 marks · Mine Development (Blast vibration) · has figure

**Question (verbatim):** In a bench blasting, as shown, 49 kg of explosive is put in each hole. The detonation time of holes, in millisecond, and the associated scale distance (SD) vs. peak particle velocity (PPV) plot for the given blast pattern is shown. The PPV at a distance of 100 m, in mm s⁻¹, is ____. (rounded off to two decimal places)
*Figure (original crop shown in the app):*
- **Front row (along the free face):** delays 0, 25, 50, 75 ms.
- **Back row:** delays 50, 75, 100 ms.
- **Predictor:** PPV = 250 (SD)^−1.5, with SD in m kg^−0.5.

**Concept.** Ground vibration is governed by the **maximum charge per delay**, not by the charge per hole or the total charge. The 25 ms delays are well above the usual 8 ms separation, so each delay acts as a separate charge.

**Working**
- **Holes per delay:** 0 → 1; 25 → 1; 50 → 2 (one in each row); 75 → 2; 100 → 1.
- **Maximum charge per delay:** $Q = 2\times49 = 98$ kg.
- **Scaled distance:**
$$SD = \frac{R}{\sqrt{Q}} = \frac{100}{\sqrt{98}} = 10.1015\ \text{m kg}^{-0.5}$$
- **Peak particle velocity:**
$$PPV = 250\,(10.1015)^{-1.5} = \frac{250}{32.106} = 7.787\ \text{mm s}^{-1}$$

**Answer: 7.79 mm/s**

**Common mistakes**
- Using 49 kg (one hole) gives 4.63 mm/s.
- Using the total 343 kg gives 19.93 mm/s.

*Key check:* official range **7.50 to 8.00** → agrees.

---

## GATE 2026 · MN · Q.63 · NAT · 2 marks · Engineering Mechanics (Trusses) · has figure

**Question (verbatim):** A truss PQR carries vertical load of 10 kN at Q as shown. The force in member PR, in kN, is ____. (rounded off to two decimal places)

*Figure:*
- **Supports:** P is pinned; R is on a roller.
- **Geometry:** PR is horizontal, 5 m long. The angle at P is 60° and the angle at R is 30°, so the angle at Q is 90°.
- **Load:** 10 kN acts vertically down at Q.

**Geometry**
- The angle at Q is 90°, so $PQ = 5\cos60^\circ = 2.5$ m.
- Q lies $2.5\cos60^\circ = 1.25$ m to the right of P.

**Reactions**
- Take moments about P: $R_R\times5 = 10\times1.25$, so $R_R = 2.5$ kN.
- Then $R_P = 7.5$ kN. There is no horizontal reaction, because the load is vertical.

**Joint R** (tension positive; member QR rises at 30° towards Q):
- Vertical: $F_{RQ}\sin30^\circ + 2.5 = 0$, so $F_{RQ} = -5.00$ kN (compression).
- Horizontal: $-F_{RQ}\cos30^\circ - F_{RP} = 0$, so $F_{RP} = 5\cos30^\circ = 4.330$ kN (tension).

*Check at joint P:*
- $F_{PQ} = -7.5/\sin60^\circ = -8.660$ kN (compression).
- Horizontal: $-8.660\cos60^\circ + 4.330 = 0$ ✓

**Answer: 4.33 kN (tension)**

*Key check:* official range **4.00 to 4.50** → agrees.

---

## Example of a key disagreement (how the app will show it)

### GATE 2020 · MN · Q.33 · MCQ · 2 marks · Engineering Mechanics (Strain energy)

**Question (verbatim):** A cylindrical sample of cross-sectional area A, length L, and Young's Modulus E, is subjected to a constant uniaxial load P. Within the elastic limit of loading, the total strain energy stored is
(A) 2P²L/AE (B) P²L/2AE (C) PL/A²E (D) P²L/AE

**Working.** Elastic extension is $\delta = PL/AE$. The answer depends on how the load is applied.
- **Gradually applied** (the load rises from 0 to P): $U = \tfrac12 P\delta = \dfrac{P^2L}{2AE}$, option (B). This is the standard textbook result for "strain energy stored".
- **Suddenly applied** (P constant from the start): the peak stress is $2P/A$, so $U_{max} = \dfrac{(2P/A)^2}{2E}AL = \dfrac{2P^2L}{AE}$, option (A).
- **Option (D)**, $P^2L/AE = P\cdot\delta$, is the work done by a constant force through the *static* extension. That is not the strain energy stored in the bar.

**Worked-solution answer: (B)**, or (A) if "constant load" means suddenly applied.

*Key check:* official key **D** → **DISAGREES — flagged for expert review.** The app scores this question against the official key, D, and shows this note so the learner understands both the official answer and the standard theory.
