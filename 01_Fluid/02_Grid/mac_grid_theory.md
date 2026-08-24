# MAC Grid

The MAC grid has a staggered form, meaning that different variables are at different parts of the grid. In particular, the pressure in a grid cell is at the cell center, and velocity is at the cell walls.

### How exactly is velocity being stored?
The MAC grid only stores the evaluation of the velocity field at certain points: the centers of cell walls. Furthermore, it only stores the component in the perpendicular direction to the cell wall.

2D example:

Let (i-1/2, j) be our point of interest. Suppose the velocity field evaluated at that point is [2, 3]<sup>T</sup>. Since there is a vertical cell wall at that point, we want the x component. Thus, u<sub>i-1/2, j</sub> = 2.

3D example:

Let (i, j, k+1/2) be our point of interest. Suppose the velocity field evaluated at that point is [1, -2, -3]<sup>T</sup>. Since the cell wall is an xy-plane at that point, we want the z component. Thus, w<sub>i, j, k+1/2</sub> = -3.

Keep in mind that the component values are being stored without any changes in sign. This makes computing the discrete divergence clearer, which the section below will go over.

### Discrete divergence
In 2D, let the velocity field U(x, y) = [u(x, y), v(x, y)]<sup>T</sup>. ∇ ⋅ U = ∂u/∂x + ∂v/∂y.

In 3D, let the velocity field U(x, y, z) = [u(x, y, z), v(x, y, z), w(x, y, z)]<sup>T</sup>. ∇ ⋅ U = ∂u/∂x + ∂v/∂y + ∂w/∂z.

One way to interpret divergence is how much fluid is entering or exiting a cell. If we decompose a velocity vector into its x, y, and (if applicable) z parts, then we can see that the part(s) that are parallel to the cell wall become irrelevant in calculating the amount of entering or exiting fluid. Therefore, only the component in the perpendicular direction matters.

Thinking about discrete divergence helps to understand why the component values are being stored with no changes in sign. Put briefly, because divergence is a sum of derivatives, it makes sense to have and just work with the actual component values from the grid.

Central differences is a useful formula for approximating the derivative at a point. Take, for example, ∂u/∂x at (i, j) as what we want to approximate. We want to answer how does u change along the x axis direction around (i, j)? Central differences requires a grid discretization as well as u evaluated at (i+h, j) and u evaluated at (i-h, j) where h is some small value. With the MAC grid setup, we need u(i+1/2, j) and u(i-1/2, j). Those are equivalent to the **x components of velocity vectors at (i+1/2, j) and (i-1/2, j)**, or what is represented by u<sub>i+1/2, j</sub> and u<sub>i-1/2, j</sub>.

Central differences 2D example:

(∂u/∂x)(i, j) ≈ (u(i+h, j) - u(i-h, j)) / 2h = (u<sub>i+1/2, j</sub> - u<sub>i-1/2, j</sub>) / Δx

Additionally, note that we don't need the y components, which suggests why the MAC grid only stores the x component values in the x direction, y component values in the y direction, and so on.

### Why the staggering?
In a collocated grid which stores the full velocity vectors at the cell centers, central differences says (∂u/∂x)(i, j) ≈ (u<sub>i+1, j</sub> - u<sub>i-1, j</sub>) / (2Δx). However, if u(x, y) = (-1)<sup>x</sup>, then u<sub>i+1, j</sub> - u<sub>i-1, j</sub> = (-1)<sup>i+1</sup> - (-1)<sup>i-1</sup> = 0. Even though u(x, y) = (-1)<sup>x</sup> is a highly oscillating function, (∂u/∂x)(i, j) approximates to 0 for all i and j, which should happen only if u is constant. This problem in which the derivatives of non-constant functions are 0 is called having a nontrivial null-space.

Forward or backward differences do not have this problem, but they are biased and less accurate compared to central differences. Is there a way to still use central differences?

Staggering of variables, as in the MAC grid, partly solves this problem. The nontrivial null-space comes from skipping over the point in the middle, like (i, j) in the above example. That point carries information about the oscillation but gets ignored. Instead, the MAC grid places variables so that when we use central differences for a particular point, it has two quantities, one in its right and one in its left, that are consecutive. In other words, there is no quantity at that particular point to skip over. For example, there is no u<sub>i, j</sub>.

However, this solution assumes that we never use central differences for a quantity and a point where the quantity is being stored. For example, we never try to approximate (∂u/∂x)(i+1/2, j) because otherwise, we would be left with (u<sub>i+3/2, j</sub> - u<sub>i-1/2, j</sub>) / (2Δx), skipping over u<sub>i+1/2, j</sub> and running into the same problem again.

Based on the MAC grid's specific staggering of variables, that must mean we always do differential operations with velocity where the target points are the cell centers or with pressure where the target points are the cell walls. We differentiate a quantity at points where that quantity is not being stored.