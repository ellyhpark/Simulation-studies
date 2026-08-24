# Splitting

Splitting is breaking down a complicated equation into simpler, manageable pieces. An example is taking the summands of a rate of change and updating a quantity's value after a time step by computing the contribution of each summand separately and combining all of them, either at the end or as you go.

**That can be done in parallel like so:**

dq/dt = f(q) + g(q)

With Forward Euler,

q<sup>n+1</sup> = q<sup>n</sup> + Δt f(q<sup>n</sup>) + Δt g(q<sup>n</sup>)

**Or sequentially like so:**

dq/dt = f(q) + g(q)

With Forward Euler,

q<sup>A</sup> = q<sup>n</sup> + Δt f(q<sup>n</sup>)

q<sup>n+1</sup> = q<sup>A</sup> + Δt g(q<sup>A</sup>)

A reason for using splitting is having specialized algorithms per component, so computing the contributions of components individually may be a better option. It may also be impossible to solve for the result without using splitting, which is the case for fluids.

Note that splitting, regardless of the algorithms/integrators involved, may introduce errors in the result!

### Applied to the incompressible fluid equations
Incompressible Navier-Stokes equations:

∂U/∂t + U ⋅ ∇U + ∇p/ρ = G + ν∇ ⋅ ∇U

∇ ⋅ U = 0

Without viscosity (incompressible Euler equations):

∂U/∂t + U ⋅ ∇U + ∇p/ρ = G

∇ ⋅ U = 0

Rewriting the third equation from above,

∂U/∂t = -U ⋅ ∇U - ∇p/ρ + G,

which can be broken down into three separate equations,

∂U/∂t = -U ⋅ ∇U or DU/Dt = 0

∂U/∂t = G

∂U/∂t = -∇p/ρ or ∂U/∂t + ∇p/ρ = 0 s.t. ∇ ⋅ U = 0.

For fluids, splitting is necessary and the result must be accumulated sequentially. In particular, ∇p can only be properly computed once U<sup>B</sup> exists. It would not be very meaningful if it was computed with just U<sup>n</sup>.

1. **Advection:** U<sup>n</sup> --> DU/Dt = 0 --> U<sup>A</sup>
2. **Body forces:** U<sup>A</sup> --> ∂U/∂t = G --> U<sup>B</sup>
3. **Pressure/incompressibility:** U<sup>B</sup> --> ∂U/∂t + ∇p/ρ = 0 s.t. ∇ ⋅ U = 0 --> U<sup>n+1</sup>