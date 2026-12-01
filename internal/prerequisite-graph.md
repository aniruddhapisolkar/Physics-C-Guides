# Prerequisite Graph

Internal record of the dependency structure the textbooks must satisfy. A topic may be read only when every topic that lists it here is already covered. Numbering is the official CED numbering.

## 1. Mechanics

```
1.1 Scalars and Vectors
 └─1.2 Displacement, Velocity, Acceleration ─┬─1.3 Representing Motion
                                            └─1.5 Motion in Two/Three Dimensions
1.4 Reference Frames (needs 1.2; used by 1.5, 2.1)
1.2 ─ 2.1 Systems and Center of Mass
2.1 ─ 2.2 Forces and Free-Body Diagrams
2.2 ─ 2.3 Newton's Third Law ─ 2.4 Newton's First Law ─ 2.5 Newton's Second Law
2.2 ─ 2.6 Gravitational Force
2.2 ─ 2.7 Friction
2.2 ─ 2.8 Spring Forces
2.2 ─ 2.9 Resistive Forces
2.5, 1.5 ─ 2.10 Circular Motion
2.5 ─ 3.1 Translational Kinetic Energy
1.5, 2.5 ─ 3.2 Work ─ 3.3 Potential Energy ─ 3.4 Conservation of Energy
3.2 ─ 3.5 Power
2.5 ─ 4.1 Linear Momentum ─ 4.2 Impulse ─ 4.3 Conservation of Momentum ─ 4.4 Collisions
1.2, 2.10 ─ 5.1 Rotational Kinematics
5.1, 1.2 ─ 5.2 Connecting Linear and Rotational Motion
2.2, 5.2 ─ 5.3 Torque
2.1, 5.3 ─ 5.4 Rotational Inertia
5.3, 5.4 ─ 5.5 Rotational Equilibrium
5.4 ─ 5.6 Newton's Second Law in Rotational Form
3.1, 5.1 ─ 6.1 Rotational Kinetic Energy
3.2, 5.3 ─ 6.2 Torque and Work
5.2, 4.1 ─ 6.3 Angular Momentum and Angular Impulse
6.3 ─ 6.4 Conservation of Angular Momentum
5.2, 5.6, 3.4 ─ 6.5 Rolling
2.6, 2.10, 3.4 ─ 6.6 Orbiting Satellites
2.8, 2.10, 3.4 ─ 7.1 Defining SHM
7.1 ─ 7.2 Frequency and Period
7.1, 1.3 ─ 7.3 Representing and Analyzing SHM
7.2, 3.4 ─ 7.4 Energy of SHM
7.2, 5.3, 5.4 ─ 7.5 Simple and Physical Pendulums
```

## 2. Electricity and Magnetism

```
8.1 Electric Charge and Electric Force
8.1 ─ 8.2 Conservation of Charge and Charging
8.1 ─ 8.3 Electric Fields
8.3 ─ 8.4 Fields of Charge Distributions
8.3, 8.4 ─ 8.5 Electric Flux
8.5 ─ 8.6 Gauss's Law
8.4 ─ 9.1 Electric Potential Energy
9.1 ─ 9.2 Electric Potential
9.2, 3.4 (Mech) ─ 9.3 Conservation of Electric Energy
8.6, 9.2 ─ 10.1 Electrostatics with Conductors
8.2, 10.1 ─ 10.2 Redistribution of Charge
9.2 ─ 10.3 Capacitors
10.3 ─ 10.4 Dielectrics
8.2 ─ 11.1 Electric Current
11.1 ─ 11.2 Simple Circuits
11.1 ─ 11.3 Resistance and Ohm's Law
11.2, 11.3 ─ 11.4 Electric Power
11.2, 11.3 ─ 11.5 Compound DC Circuits
11.5 ─ 11.6 Kirchhoff's Loop Rule
11.5 ─ 11.7 Kirchhoff's Junction Rule
10.3, 11.5 ─ 11.8 RC Circuits
12.1 Magnetic Fields
12.1 ─ 12.2 Magnetism and Moving Charges
12.2, 12.1 ─ 12.3 Fields of Current-Carrying Wires
12.3 ─ 12.4 Ampère's Law
12.1 ─ 13.1 Magnetic Flux
13.1, 12.2 ─ 13.2 Electromagnetic Induction
13.2 ─ 13.3 Induced Currents and Magnetic Forces
13.2 ─ 13.4 Inductance
13.4, 11.5 ─ 13.5 LR Circuits
13.4, 10.3 ─ 13.6 LC Circuits
```

## 3. Cross-subject dependencies

| E&M topic | Needs from Mechanics |
| --- | --- |
| 8.1 | vectors (1.1), work (3.2) |
| 8.3 | vector superposition (1.1, 1.5) |
| 9.1, 9.2 | potential energy and conservative fields (3.3, 3.4) |
| 9.3 | conservation of energy (3.4) |
| 10.1 | equilibrium reasoning (2.4, 5.5) |
| 11.1 | current as rate, `dq/dt` (1.2) |
| 11.2–11.8 | energy and power in circuits (3.4, 3.5) |
| 12.2, 12.3 | circular motion and cross products (2.10, 5.3) |
| 13.3 | magnetic force and Newton's second law (2.5, 12.2) |

## 4. Reverse dependencies to check in audit

- Nothing in Mechanics may require a concept introduced only in E&M.
- Mechanics 3.1 must not assume work has been defined; the kinetic-energy integral is derived from Newton's second law.
- E&M 8.6 must not assume the concept of flux has been used without 8.5.
- E&M 12.2 must define the magnetic force law before any use of `\mathbf{F} = q\mathbf{v}\times\mathbf{B}`.
- Every use of `\varepsilon_0` must follow its definition in 8.1 or 8.6.
