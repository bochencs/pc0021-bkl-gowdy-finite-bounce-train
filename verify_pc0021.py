"""Exact local identities for PROOF.md. No numerical tolerance or external inputs."""

from functools import cache
import sympy as sp


def zero(*expressions):
    for expression in expressions:
        remainder = sp.simplify(sp.expand(expression))
        if remainder != 0:
            raise AssertionError(remainder)


def ricci(metric, coordinates):
    indices = range(len(coordinates))
    inverse = metric.inv().applyfunc(sp.simplify)

    @cache
    def gamma(top, left, right):
        return sp.expand(sum(inverse[top, mid] * (
            metric[mid, left].diff(coordinates[right])
            + metric[mid, right].diff(coordinates[left])
            - metric[left, right].diff(coordinates[mid])) for mid in indices) / 2)

    def component(left, right):
        return sp.expand(sum(
            gamma(top, left, right).diff(coordinates[top])
            - gamma(top, left, top).diff(coordinates[right])
            + sum(gamma(top, top, mid) * gamma(mid, left, right)
                  - gamma(top, right, mid) * gamma(mid, left, top)
                  for mid in indices) for top in indices))

    return sp.Matrix(len(indices), len(indices), component)


tau, pos, orb_y, orb_z = coordinates = sp.symbols('tau x y z', real=True)
pol, mix, lam = [sp.Function(name)(tau, pos) for name in ('P', 'Q', 'lambda')]
area = sp.exp(-tau)
lapse = sp.exp((lam - 3*tau)/4)
frame = sp.Matrix([[lapse/area, 0, 0], [0, 1, mix], [0, 0, 1]])
frame = sp.diag(1, sp.exp((pol-tau)/2), sp.exp((-pol-tau)/2)) * frame
space = (frame.T * frame).applyfunc(sp.expand)
metric = sp.diag(-lapse**2, space)
vel, grad, spin, wall = state = sp.Matrix([
    pol.diff(tau), area*pol.diff(pos), sp.exp(pol)*mix.diff(tau),
    area*sp.exp(pol)*mix.diff(pos)])
energy = state.dot(state)
flux = vel*grad + spin*wall
wave = {
    pol.diff(tau, 2): area**2*pol.diff(pos, 2) + spin**2-wall**2,
    mix.diff(tau, 2): area**2*mix.diff(pos, 2)
    + 2*(grad*wall-vel*spin)*sp.exp(-pol)}
constraints = {lam.diff(tau): -energy, lam.diff(pos): -2*flux/area}
rules = dict(constraints)
for coordinate in (tau, pos):
    for derivative, value in constraints.items():
        rules[derivative.diff(coordinate)] = value.diff(coordinate).xreplace(wave)
zero((flux.diff(tau)+flux-area*energy.diff(pos)/2).xreplace(wave))
zero(*ricci(metric, coordinates).xreplace(rules).xreplace(wave))
print('PASS: full 4D Ricci and constraint propagation')


def source(speed, slope, rotation, curvature):
    return sp.Matrix([rotation**2-curvature**2, -slope,
                      -speed*rotation+slope*curvature,
                      (speed-1)*curvature-slope*rotation])


swap = sp.eye(4)[[1, 0, 3, 2], :]
zero(*(state.diff(tau).xreplace(wave)-area*swap*state.diff(pos)-source(*state)))
dual = frame.inv().applyfunc(sp.simplify)
expansion = (2*dual.T*space.diff(tau)*dual).xreplace(constraints)
expected = sp.Matrix([[1-energy, 0, 0], [0, 2*(vel-1), 2*spin],
                      [0, 2*spin, -2*(vel+1)]])
zero(*(expansion-expected), expansion.trace()+3+energy)
zero(*(frame.diff(pos)*dual*area-sp.Matrix([[area*lam.diff(pos)/4, 0, 0], [0, grad/2, wall],
                                             [0, 0, -grad/2]])))
scalar = (space.inv()*ricci(space, coordinates[1:])).trace()
zero(lapse**2*scalar+(grad**2+wall**2)/2,
     16*lapse**2*scalar+expected.trace()**2-(expected*expected).trace())
print('PASS: evolution, coframe, expansion, scalar curvature, Hamiltonian')

speed, rotation, curvature = sp.symbols('V W Y', nonzero=True)
flow = source(speed, 0, rotation, curvature)
zero(flow[2]/rotation+flow[3]/curvature+1,
     2*sp.Matrix([speed, 0, rotation, curvature]).dot(flow)+2*curvature**2,
     flow[0]+curvature**2-rotation**2, -flow[0]+rotation**2-curvature**2)
variables = sp.symbols('v xg w yg')
for orientation in (-1, 1):
    projection = sp.Matrix([[1, orientation, 0, 0], [0, 0, 1, orientation]])
    amplitude = projection*sp.Matrix(variables)
    zero(amplitude.dot(projection*source(*variables)
                       + orientation*sp.Matrix(variables[1::2])))
linear = source(*variables).jacobian(variables).subs(dict(zip(variables, (speed, 0, 0, 0))))
zero(*(linear-sp.diag(0, -1, -speed, speed-1)))
radius, elapsed, center, loss, offset, following = sp.symbols('r s T D b c')
next_center = (loss+offset+following+radius*center)/(radius-1)
zero(-loss-elapsed-(offset-radius*(elapsed-center))
     - (following+(radius-1)*(elapsed-next_center)))
phase = sp.exp(radius*(elapsed-center))
tangent = (phase**2-1)/(phase**2+1)
pulse = 2*radius*phase/(phase**2+1)
for sign in (-1, 1):
    for profile in (sp.Matrix([1-radius*tangent, 0, 0, sign*pulse]),
                    sp.Matrix([radius*tangent, 0, sign*pulse, 0])):
        zero(*(profile.diff(elapsed)-source(*profile)))


def kasner(parameter):
    return sp.Matrix([parameter**2-1, 2*(1-parameter), 2*(1+parameter)])/(3+parameter**2)


first, second, third = exponents = kasner(speed)
zero(sum(exponents)-1, exponents.dot(exponents)-1,
     *(kasner(2-speed)-sp.Matrix([first+2*second, -second, third+2*second])/(1+2*second)),
     *(kasner(-speed)-sp.Matrix([first, third, second])),
     *(sp.Matrix([1-speed**2, 2*(speed-1), -2*(1+speed)])+(3+speed**2)*exponents))
print('PASS: wall flow, linearization, matching, signed profiles and Kasner maps')

rate, tilt = sp.symbols('a b', real=True)
argument = rate*tau+tilt*pos
factor = sp.exp(argument)+sp.exp(-argument)
potential = sp.log(factor)
example = {pol: tau-potential, mix: 2*rate*pos-tilt*area**2,
           lam: -rate**2*tau+tilt**2*area**2/2-2*rate*tilt*pos+2*potential-tau}
for derivative, value in (wave | constraints).items():
    zero((derivative-value).subs(example).doit())
fraction = (sp.exp(argument)-sp.exp(-argument))/factor
zero(*(state.subs(example).doit()-sp.Matrix([
    1-rate*fraction, -tilt*area*fraction, 2*tilt*area/factor, 2*rate/factor])))
zero(*(sp.Matrix([sum(exponents[index]*exponents[other] for other in range(3)
                       if other != index) for index in range(3)])
       - exponents.applyfunc(lambda entry: entry*(1-entry))))
print('PASS: explicit inhomogeneous solution and limiting vacuum contraction')
