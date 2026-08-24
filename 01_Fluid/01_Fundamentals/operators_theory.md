# Operators

### Gradient (of a scalar or vector-valued function)
*Here, we'll focus on scalar functions.*

∇f(x, y, ..., w) = [∂f/∂x, ∂f/∂y, ..., ∂f/∂w]<sup>T</sup>

*Gradient helps us evaluate the directional derivative, which measures how fast a multivariable function f changes given a point p and a direction v:*

Let ∇f(x, y, ..., w) = [∂f/∂x, ∂f/∂y, ..., ∂f/∂w]<sup>T</sup> and v = [v<sub>1</sub>, v<sub>2</sub>, ..., v<sub>n</sub>]<sup>T</sup>

Directional derivative df<sub>p</sub>(v) = ∇f(p) · v = (∂f/∂x * v<sub>1</sub> + ∂f/∂y * v<sub>2</sub> + ... + ∂f/∂w * v<sub>n</sub>)(p)

*Gradient also estimates function values near a point p:*

Let ∇f(x, y, ..., w) = [∂f/∂x, ∂f/∂y, ..., ∂f/∂w]<sup>T</sup> and ∆p = [∆x, ∆y, ..., ∆w]<sup>T</sup>

f(p + ∆p) ≈ f(p) + ∇f(p) · ∆p = f(p) + (∂f/∂x * ∆x + ∂f/∂y * ∆y + ... + ∂f/∂w * ∆w)(p)

*If f is only a function of x, then ∇f(x) = df/dx.*

### Divergence (of a vector field)
*Divergence measures how much the nearby vectors of a point diverge. If they diverge (expand), then the divergence value is positive. If they converge (collapse), then the divergence value is negative.*

Let vector field U(x, y, ..., w) = [P<sub>1</sub>(x, y, ..., w), P<sub>2</sub>(x, y, ..., w), ..., P<sub>n</sub>(x, y, ..., w)]<sup>T</sup>

∇ · U = ∂P<sub>1</sub>/∂x + ∂P<sub>2</sub>/∂y + ... + ∂P<sub>n</sub>/∂w

### Curl (of a 3D vector field)
*Curl measures how fast and in what direction the nearby vectors of a point p are rotating. Applying the curl operator results in another 3D vector field. Evaluation of that vector field at p, or the resulting vector, has a **magnitude and direction** that tells us about the **rotational speed and direction** near p in the original vector field.*

*Half of the resulting vector's magnitude = rotational speed*

*Direction of the resulting vector = axis of rotation, which indicates the direction of rotation with the right-hand rule*

Let vector field U(x, y, z) = [P(x, y, z), Q(x, y, z), R(x, y, z)]<sup>T</sup>

∇ x U = [∂R/∂y - ∂Q/∂z, ∂P/∂z - ∂R/∂x, ∂Q/∂x - ∂P/∂y]<sup>T</sup>

### Laplacian (of a scalar function, vector field, or matrix field)
*Here, we'll focus on scalar functions.*

*Laplacian measures how much of a minima or maxima a point p is for a function f. If p is a local minima, then taking the Laplacian would give us a positive scalar value. If p is a local maxima, then taking the Laplacian would give us a negative scalar value.*

Let ∇f(x, y, ..., w) = [∂f/∂x, ∂f/∂y, ..., ∂f/∂w]<sup>T</sup>

∇ · ∇f(x, y, ..., w) = [∂/∂x, ∂/∂y, ..., ∂/∂w]<sup>T</sup> · [∂f/∂x, ∂f/∂y, ..., ∂f/∂w]<sup>T</sup> = ∂<sup>2</sup>f/∂x<sup>2</sup> + ∂<sup>2</sup>f/∂y<sup>2</sup> + ... + ∂<sup>2</sup>f/∂w<sup>2</sup>

*Laplace's equation:* ∇ · ∇f = 0

*Poisson equation:* ∇ · ∇f = q or ∇ · (a∇f) = q where a(x<sub>0</sub>) is a scalar field

*If f is only a function of x, then ∇ · ∇f(x) = d<sup>2</sup>f/dx<sup>2</sup>.*