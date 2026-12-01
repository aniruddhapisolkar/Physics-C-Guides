# Audit Test Instrument

Representative AP-level tasks used in Phase 3 to test whether combinations of knowledge units are sufficient. Not learner-facing and not exam material; each task is original and asks for a capability the course must supply.

Pass condition for a task: the textbook, read in curriculum order, supplies every step without external knowledge, and the stated answer is the one the text's own rules produce.

## Mechanics

### Unit 1 — Kinematics
1. From a velocity–time graph with a negative linear segment, find displacement and the instant of maximum speed by integration. Requires: signed area, `v=dv/dt` inverse.
2. A ball is thrown at 30° from a 12 m cliff; find range and impact speed. Requires: component decomposition, independent axes, quadratic root selection.
3. Design a procedure using a ramp and photogates to test whether acceleration is constant. Requires: experimental design, `a = Δv/Δt`, uncertainty reasoning.

### Unit 2 — Force and Translational Dynamics
1. Two blocks, one on a table connected over a pulley to a hanging mass, with friction; find acceleration and tension. Requires: system and single-body analysis, friction law, constraint `a₁=a₂`.
2. A car on a banked curve with friction at a stated speed; find the minimum safe speed. Requires: radial acceleration, static friction direction reasoning.
3. A mass hangs from two angled ropes; find both tensions and the range of angles for which neither exceeds a limit. Requires: equilibrium, components, inequality reasoning.

### Unit 3 — Work, Energy, and Power
1. A block slides down a curved frictionless track of given shape; find speed at the bottom by work integration and by energy conservation, and show agreement. Requires: line integral of gravity, path independence.
2. A spring launcher with friction over part of the path; find the launch compression for a target range. Requires: energy accounting with non-conservative work.
3. From a force–position graph, find the equilibrium and classify its stability. Requires: `F=-dU/dx`, second-derivative test.

### Unit 4 — Linear Momentum
1. A bullet embeds in a block on a rough surface; find the sliding distance. Requires: inelastic collision then work–energy, and the recognition that momentum is not conserved during sliding.
2. Two pucks collide elastically at an angle; find final velocities. Requires: 2D momentum components plus kinetic-energy equation, and the equal-mass perpendicular-result special case.
3. A variable-mass system (falling chain or leaking cart); decide whether momentum conservation applies. Requires: system-boundary reasoning, `F_ext = dp/dt`.

### Unit 5 — Torque and Rotational Dynamics
1. A uniform beam hinged at one end held by a cable; find tension and hinge force. Requires: rotational equilibrium about a chosen pivot, force equilibrium.
2. A pulley with mass and a hanging block; find acceleration and string tension difference across the pulley. Requires: `τ=Iα`, `a=Rα`, and why tension is not uniform.
3. Find the rotational inertia of a composite body about an off-center axis. Requires: parallel-axis theorem and additivity.

### Unit 6 — Energy and Momentum of Rotating Systems
1. A disk drops onto a rotating disk; find final angular velocity and energy lost. Requires: angular momentum conservation, `K=½Iω²`.
2. A sphere rolls without slipping down an incline; find acceleration and the friction force, and state the condition for rolling. Requires: rolling constraint, static friction as the enabler, energy comparison across shapes.
3. A satellite is moved between circular orbits; find the work and the speed change. Requires: orbital energetics, `v=√(GM/r)`, and the counterintuitive result that speed decreases in a higher orbit.

### Unit 7 — Oscillations
1. A mass on a spring released from rest with given amplitude; find position, velocity, and phase at a later time. Requires: SHM solution, phase constant from initial conditions.
2. A physical pendulum of given shape; find its period and the length of the equivalent simple pendulum. Requires: `T=2π√(I/mgd)`, small-angle validity.
3. Decide whether a given potential is approximately harmonic near a minimum, and find the period. Requires: Taylor expansion, `ω=√(U''/m)`.

## Electricity and Magnetism

### Unit 8 — Charges, Fields, and Gauss's Law
1. Three charges at the corners of a square; find the field at the fourth corner. Requires: superposition, vector components, `1/r²` scaling.
2. Find the field of a finite line of charge on its perpendicular bisector, then take the infinite limit. Requires: `dq` integration, symmetry cancellation, limit reasoning.
3. A spherical shell with a point charge inside; find the field in all three regions. Requires: Gauss's law with chosen surfaces, and the shell's internal field.

### Unit 9 — Electric Potential
1. Find the potential on the axis of a charged ring and the field from it. Requires: scalar integration, `E=-dV/dx`.
2. A charge moves between two points in a non-uniform field; find the work by both potential difference and direct integration. Requires: path independence of conservative fields.
3. Find the potential energy of a three-charge configuration and the escape speed of one charge. Requires: pairwise sums, energy conservation.

### Unit 10 — Conductors and Capacitors
1. A conducting shell with a cavity containing a charge; find the charge on each surface and the field everywhere. Requires: conductor electrostatics, Gauss's law, shielding.
2. Find the capacitance of a cylindrical capacitor by integrating the field. Requires: `C=Q/ΔV`, `V` from `E` integration.
3. A capacitor filled partly with dielectric; find the new capacitance and the change in stored energy with the battery connected and disconnected. Requires: `κ`, `E` reduction, and the two boundary conditions on `Q` versus `V`.

### Unit 11 — Electric Circuits
1. A two-loop circuit with two batteries; find all currents. Requires: Kirchhoff's rules, sign conventions, solving a linear system.
2. Find the equivalent resistance of a resistor network that is not a simple series–parallel combination, using symmetry. Requires: node identification and symmetry argument.
3. A battery with internal resistance powers a variable load; find the load for maximum power and explain the efficiency. Requires: power transfer reasoning, `P=I²R`.

### Unit 12 — Magnetic Fields
1. Find the magnetic field at the center of a semicircular wire plus two straight segments. Requires: Biot–Savart for arcs and straight segments, `d\ell×\hat r` direction.
2. A charged particle enters a region with crossed `E` and `B`; find the velocity that passes undeflected and the motion otherwise. Requires: Lorentz force, circular motion radius.
3. Find the field inside a toroid and outside it. Requires: Ampère's law with a circular path and enclosed-current counting.

### Unit 13 — Electromagnetic Induction
1. A rod slides on rails in a uniform field; find the induced emf, current, force, and terminal speed. Requires: motional emf, Lenz's law, `F=ILB`, and the energy-balance check.
2. A loop rotates in a field; find the emf as a function of time and the peak value. Requires: `Φ_B` with `cos ωt`, differentiation.
3. An LR circuit is switched on; find the current and the energy stored, and the time to reach half the final current. Requires: exponential solution, time constant, and the inductor's opposition to change.
