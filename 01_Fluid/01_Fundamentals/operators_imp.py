# global constants
EPS = 0.01

# point must have the size (dimension) that function or vector field requires

# return approximation of ∂f/∂r evaluated at p, where
#   p_left and p_right are nearby points of p along the "r" axis
def central_difference(f: function, p_left: list, p_right: list) -> float:
    return (f(p_right) - f(p_left)) / (2 * EPS)

# return approximation of ∇f evaluated at p
def gradient(f: function, p: list) -> list:
    gradf_p = []

    # deep copy p
    p_left = [p[i] for i in range(len(p))]
    p_right = [p[i] for i in range(len(p))]

    for i in range(len(p)):
        p_left[i] -= EPS
        p_right[i] += EPS

        gradf_p.append(central_difference(f, p_left, p_right))

        p_left[i] += EPS
        p_right[i] -= EPS
    
    return gradf_p

# U = vector field with functions like P1, P2, ..., Pn as its components
# return approximation of ∇ · U evaluated at p
def divergence(U: list, p: list) -> float:
    divU_p = 0.0
    
    # deep copy p
    p_left = [p[i] for i in range(len(p))]
    p_right = [p[i] for i in range(len(p))]

    for i in range(len(p)):
        p_left[i] -= EPS
        p_right[i] += EPS

        divU_p += central_difference(U[i], p_left, p_right)

        p_left[i] += EPS
        p_right[i] -= EPS
    
    return divU_p

# U = 3D vector field with functions P, Q, and R as its components
# return approximation of ∇ x U evaluated at p
def curl(U: list, p: list) -> list:
    curlU_p = []

    gradP_p = gradient(U[0], p)
    gradQ_p = gradient(U[1], p)
    gradR_p = gradient(U[2], p)

    curlU_p.append(
        gradR_p[1] - gradQ_p[2]
    )
    curlU_p.append(
        gradP_p[2] - gradR_p[0]
    )
    curlU_p.append(
        gradQ_p[0] - gradP_p[1]
    )
    return curlU_p

# return approximation of ∇ · ∇f evaluated at p
def laplacian(f: function, p: list) -> float:
    laplacianf_p = 0.0

    # deep copy p
    p_double_left = [p[i] for i in range(len(p))]
    p_double_right = [p[i] for i in range(len(p))]

    for axis in range(len(p)):
        # take partial derivative twice:
        # 1. compute partial derivative values at nearby points
        # 2. compute second partial derivate value at p with those values from step 1
        
        # 1.
        # neighbors of nearby points, all shifted in the current axis direction by a small amount
        p_double_left[axis] -= 2 * EPS
        p_double_right[axis] += 2 * EPS

        # partial derivative values at the nearby points
        pd_left = central_difference(f, p_double_left, p)
        pd_right = central_difference(f, p, p_double_right)

        # 2.
        # second partial derivative value at p
        laplacianf_p += (pd_right - pd_left) / (2 * EPS)

        # clean up
        p_double_left[axis] += 2 * EPS
        p_double_right[axis] -= 2 * EPS
    
    return laplacianf_p