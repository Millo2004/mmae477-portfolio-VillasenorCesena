# Design Decision Log

Every consequential design decision gets a row **when it is made**, not
reconstructed later. This log is the backbone of every design review and
defense this semester, they ask exactly these questions.

| # | Date | Decision | Alternatives considered | Criteria used | Evidence (link) | Assumptions still uncertain |
|---|---|---|---|---|---|---|
| 1 | 8/21 | Choose track B - Human-piloted drone | unmanned | time constraints - I will be graduated before the semester where we do automation  | https://github.com/Millo2004/mmae477-portfolio-VillasenorCesena/blob/main/00-drone-sizing-exercise/sizing-table.csv | not knowledgeable enough to know what i don't know |
| 2 | 8/28 | Choose Pro Iv motors | other two motors given by the professor + my original 00 motor | datasheet available + enough thrust + low cell count | https://github.com/Millo2004/mmae477-portfolio-VillasenorCesena/tree/main/01-precision-sizing | still not sure if the decisions im making are the right ones simply because i don't know enough yet |
| 3 | 9/18 | Aluminum flat plate + carbon fiber round tube | Carbon fiber plate + aluminum tube | real commercially available sizes + density + self-weight comparison | https://www.onlinemetals.com/en/buy/aluminum/0-125-x-0-5-aluminum-rectangle-bar-6061-t6511-extruded/pid/20371 https://dragonplate.com/dragonplate-carbon-tube-10mm-od-x-288id-x-24 | snot sure how much of the difference is caused by material vs geometry; stress and stiffness haven't been checked yet |
| 4 | 10/22 | Continued using the 6061-T6 aluminum flat plate (12.7 × 3.175 mm) for the beam analysis | The hand-calculated deflection was 0.30423 mm, compared to 0.2981 mm from Inventor FEA, a difference of only 2.01%. Mid-span stress also agreed closely (2.51% difference), while root stress differed by 25.19% due in part to the nonuniform stress distribution near the fixed constraint | 04-deflection/calc-table.csv, 04-deflection/reflection.md, and Inventor simulation screenshots | https://github.com/Millo2004/mmae477-portfolio-VillasenorCesena/tree/main/04-deflection | The actual arm-to-frame connection and motor mount may produce different stress concentrations than the simplified beam model. |
**A good row survives the question: "Why should I believe this was the right
call?"** If the evidence link is empty, the decision isn't defensible yet.
That's a to-do, and the last column says what must be modeled or measured
before it's settled.
