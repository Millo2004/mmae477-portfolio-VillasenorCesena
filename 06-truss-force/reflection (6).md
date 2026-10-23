# Reflection — truss arm force paths

## Case 2A vs. Case 2B

- Case 2A: which member has the largest \(|N|\), and is it in tension or
  compression?
  Member BD has the largest force magnitude at -1000 gf, meaning it is
  in compression.

- Case 2B: which member has the largest \(|N|\), and is it in tension or
  compression?
  Member CE has the largest force magnitude at +1000 gf, meaning it is
  in tension.

- Is the maximum force magnitude the same or different between 2A and 2B?
  Both configurations have the same maximum force magnitude of 1000 gf.
  However, the critical force is compressive in Case 2A and tensile in
  Case 2B.

- If the magnitudes are the same, why can the distinction between tension
  and compression still matter for a slender truss member?
  Compression can cause a slender member to buckle before reaching the
  material's yield strength. A member in tension does not experience this
  instability, so two members carrying the same axial force magnitude
  may have different failure risks.


## The vertical member in Case 2B

- What force did you obtain in member `BC`?
  The force in BC was 0 gf, making it a zero-force member under this
  loading condition.

- Explain this result directly from equilibrium of joint `B`. Which forces
  are available to balance the vertical direction at that joint?
  At joint B, members AB and BD are both horizontal, so neither contributes
  a vertical force. Since there is no external vertical load applied at B,
  the only possible vertical force comes from BC. Therefore, vertical
  equilibrium requires the axial force in BC to equal zero.

- Does this mean `BC` is unnecessary in a real quadcopter arm? Why or why
  not? Name at least two loading situations in which the answer could
  change.
  No. BC is a zero-force member only under the specific loading and
  idealized assumptions used in this analysis. During asymmetric motor
  thrust, maneuvering, or landing impacts, the force distribution would
  change, potentially causing BC to carry a load. It could also contribute
  to the structural stability and stiffness of the actual frame.


## Adding more cells at fixed arm size

For this section, `L_total = 120 mm`, `h = 30 mm`, and `P = 250 gf` remain
fixed while the number of cells is increased.

- As `n` increases, what happens to the cell width?
  The cell width decreases because the same 120 mm arm is divided into
  more sections. It decreases from 60 mm with two cells to 40 mm with
  three cells, 30 mm with four cells, and 20 mm with six cells.

- What happens to the magnitude of the diagonal-member force? Explain this
  geometrically in terms of the diagonal angle.
  The diagonal-member force decreases as more cells are added. It drops
  from 559.017 gf with two cells to 300.463 gf with six cells. As the
  cell width decreases while the height stays constant, the diagonals
  become steeper. This increases their vertical force component relative
  to their total axial force, allowing them to support the same vertical
  load with a smaller axial force.

- What happens to the maximum \(|N|\) anywhere in the truss as `n`
  increases?
  The maximum member-force magnitude remains constant at 1000 gf for
  both families, regardless of the number of cells.

- Why is this trend different from the trend in the diagonal force? Relate
  your answer to the overall bending moment that the arm has to transmit
  near the body.
  Although the diagonal forces decrease, the maximum chord force remains
  constant because the overall arm length and applied thrust do not
  change. The bending moment at the root remains M = PL = 250(120) =
  30,000 gf*mm. With a constant truss depth of 30 mm, the required
  chord-force couple remains F = M/h = 1000 gf. Adding cells changes how
  the forces are distributed internally but does not reduce the moment
  that must be transferred to the body.

- In Family A, is the root-region chord carrying the largest load primarily
  in tension or compression?
  The upper root chord carries the maximum force of -1000 gf, meaning
  it is in compression.

- In Family B, is the root-region chord carrying the largest load primarily
  in tension or compression?
  The lower root chord carries the maximum force of +1000 gf, meaning
  it is in tension.


## Design interpretation

- Based only on axial-force magnitude, does increasing the number of cells
  make the truss unambiguously better?
  No. Although adding cells decreases the axial forces in the diagonal
  members, the maximum force anywhere in the structure remains 1000 gf.
  Therefore, increasing the number of cells does not necessarily improve
  the overall load-carrying capability.

- What additional penalties or failure modes could appear as more members
  are added? Consider at least mass, joints/fasteners, manufacturability,
  and buckling.
  Adding members may increase the overall mass of the arm and require
  additional joints or fasteners. This can complicate manufacturing and
  assembly while introducing more potential failure points. Compressive
  members may also experience buckling, and the additional connections
  could create stress concentrations or loosen over time. Although shorter
  members may improve resistance to buckling, these benefits would need
  to be compared against the additional weight and complexity.

- If you had to choose between Family A and Family B for this idealized
  upward-thrust load before doing a full buckling analysis, which load-path
  feature would you pay the most attention to, and why?
  I would focus primarily on which members experience the largest
  compressive forces and their susceptibility to buckling. Family A
  carries its maximum 1000 gf force through the upper root chord in
  compression, while Family B carries its maximum through the lower root
  chord in tension. This makes Family B potentially preferable because
  its most heavily loaded member is not susceptible to compressive
  buckling. However, Family B also has compressed diagonal members,
  so I would need to examine their lengths and cross sections before
  making a final decision.


## Anything still hard to pin down

The largest uncertainty is how accurately the pin-jointed truss represents
an actual quadcopter arm. In reality, the connections are not perfect pins,
and the members would experience some bending and shear in addition to
axial forces. The frame would also experience torsion from the motors,
vibrations, asymmetric thrust, and impact loads during landing. The
simplified model does not account for these effects or the stiffness of
the joints and mounting points. A more detailed structural analysis would
be needed to evaluate buckling, stress concentrations, and overall frame
stiffness before choosing a final configuration.
