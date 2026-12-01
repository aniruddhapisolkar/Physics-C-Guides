# Shared Notation

Fixed across both textbooks. Authors must not introduce a conflicting symbol for a quantity listed here; new symbols are appended to this table when first used.

## 1. Global conventions

| Convention | Rule |
| --- | --- |
| Vectors | Bold: `\mathbf{v}`, `\mathbf{F}`, `\mathbf{r}`. Never `\vec`; the bold form is used in both textbooks. Magnitude of a vector is the same letter italic: $v=\lvert\mathbf{v}\rvert$. |
| Unit vectors | `\hat{x}`, `\hat{y}`, `\hat{z}`, `\hat{r}`, `\hat{n}`, `\hat{\theta}`, `\hat{\phi}`. |
| Components | Subscript from the axis: `v_x`, `F_y`, `E_z`; never `v1` for components. |
| Time derivative | Dot: `\dot{x}`, `\dot{p}`, `\dot{q}`. Second derivative only in explicit form `d^2x/dt^2`. |
| Path/line integral | `\int_A^B` with an explicit path when the path matters. |
| Closed integral | `\oint`. |
| Change | `\Delta`; final minus initial. |
| Infinitesimal element | `dq`, `dm`, `dA`, `dV`, `d\ell`, `dA` with subscript for the body (`dq'`) when source and field point differ. |
| Indexing | Source points primed: `dq'` at `\mathbf{r}'`; field point unprimed `\mathbf{r}`. |
| Units | SI, upright, thin space before: `9.8\ \mathrm{m/s^2}`. |
| Significant figures | Three in examples unless the data imply otherwise. |
| Constants | `g = 9.8\ \mathrm{m/s^2}` (never 9.81), `G = 6.67\times10^{-11}`, `k = 1/(4\pi\varepsilon_0)`, `e = 1.60\times10^{-19}\ \mathrm{C}`, `\varepsilon_0 = 8.85\times10^{-12}`, `\mu_0 = 4\pi\times10^{-7}`, `c = 3.00\times10^8`. |
| Approximation marker | `\approx` for approximations, `=` for exact results, `\propto` for proportionality. |
| Sign convention | State the axis or the reference point before the first signed equation in a topic. |
| Bra-ket, complex numbers, phasors | Not used. |

## 2. Mechanics symbols

| Symbol | Quantity |
| --- | --- |
| `x`, `y`, `\mathbf{r}` | position, position vector |
| `\Delta x`, `s` | displacement; path length |
| `v`, `\mathbf{v}`, `\omega` | velocity; angular velocity |
| `a`, `\mathbf{a}`, `\alpha` | acceleration; angular acceleration |
| `m`, `M` | mass |
| `\mathbf{F}`, `F` | force; magnitude |
| `\mathbf{F}_{\mathrm{net}}` | net force |
| `\mu_s`, `\mu_k` | static, kinetic friction coefficients |
| `k` | spring constant (E&M uses `k` only as Coulomb constant, written `k = 1/(4\pi\varepsilon_0)`) |
| `W`, `P` | work; power |
| `K`, `U`, `E` | kinetic, potential, total mechanical energy |
| `\mathbf{p}`, `J` | linear momentum; impulse |
| `\mathbf{r}\times\mathbf{F}` | torque, written `\tau` |
| `I`, `I_{\mathrm{cm}}` | rotational inertia about an axis; about the center of mass |
| `L`, `\mathbf{L}` | angular momentum |
| `T`, `f`, `\omega` | period; frequency; angular frequency |
| `\theta`, `\phi` | angle; phase |
| `A`, `\varphi` | amplitude; phase constant (avoid `\phi` for phase constant) |

## 3. Electricity and magnetism symbols

| Symbol | Quantity |
| --- | --- |
| `q`, `Q` | charge; source charge |
| `\lambda`, `\sigma`, `\rho` | linear, surface, volume charge density |
| `\mathbf{E}`, `E` | electric field; magnitude |
| `\Phi_E`, `\Phi_B` | electric, magnetic flux |
| `V`, `\Delta V`, `\mathcal{E}` | electric potential; potential difference; emf |
| `U_E` | electric potential energy |
| `C`, `C_{\mathrm{eq}}` | capacitance; equivalent capacitance |
| `\kappa` | dielectric constant |
| `I`, `i` | current (capital `I` in circuit equations; `i` only where current is time-dependent and lowercase is clearer) |
| `R`, `R_{\mathrm{eq}}` | resistance; equivalent resistance |
| `\rho` | volume charge density in electrostatics; resistivity in circuit topics. The two never appear in the same topic, and each is defined where it is used. |
| `\mathbf{B}`, `B` | magnetic field; magnitude |
| `\mathbf{A}` | magnetic vector potential — not used |
| `\mu` | magnetic dipole moment |
| `L` (in circuits) | inductance; always `L` with the unit `\mathrm{H}` nearby to separate it from angular momentum |
| `\tau = RC`, `\tau = L/R` | time constants |
| `\mathbf{v}_d` | drift velocity |
| `n`, `e` | carrier number density; elementary charge |

## 4. Shared symbols that carry two meanings

Only these three collisions exist and are resolved as stated:

1. `k` — spring constant in Mechanics, Coulomb constant in E&M. Each textbook defines it on first use; never use `k` for both in one topic.
2. `L` — angular momentum in Mechanics, inductance in E&M. In E&M, angular momentum is written `\mathbf{L}_{\mathrm{ang}}` if it must appear.
3. `\rho` — volume charge density in electrostatics, resistivity in circuit topics. Defined locally; the two never share a topic.

No other symbol may be reused with a different meaning across the two textbooks.
