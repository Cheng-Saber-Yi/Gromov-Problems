"""Exact local identities in the revised paper. No global proof is inferred."""
import sympy as sp
z,t,h,k,u=sp.symbols('z t h k u',real=True)
a,b,L=sp.symbols('a b L',positive=True)
v=sp.Matrix([1,0])
w=sp.Matrix([0,1])
f=(2-sp.cos(t))*v+sp.sin(t)*w
n=-sp.cos(t)*v+sp.sin(t)*w
d=f.diff(t)
cases=[]
def test(name,expr):
    r=sp.simplify(sp.trigsimp(sp.expand(expr)))
    assert r==0, (name,r)
    cases.append(name)
test('unit normal',n.dot(n)-1)
test('orthogonality',d.dot(n))
test('unit meridian',d.dot(d)-1)
test('outer arc initial derivative',d.dot(w).subs(t,sp.pi)+1)
test('normal acceleration',(d.diff(t)+n).dot(d.diff(t)+n))
test('height',f.dot(f)/2-sp.Rational(5,2)+2*sp.cos(t))
test('support',f.dot(n)-(1-2*sp.cos(t)))
test('constant offset',(f-n-2*v).dot(f-n-2*v))
test('moving offset',(f+n).dot(f+n)-8*(1-sp.cos(t)))
test('speed identity',2*h-(h-sp.Rational(3,2))**2-(h-sp.Rational(1,2))*(sp.Rational(9,2)-h))
test('model ascent',sp.diff(f.dot(f)/2,t)-2*sp.sin(t))
test('separated equation',2*sp.sin(t)*sp.diff(sp.tan(t/2),t)-2*sp.tan(t/2))
test('projection rank countertest', (5+4*z-(1+2*z)**2).subs(z,-sp.Rational(3,4))-sp.Rational(7,4))
test('mixed covering',sp.Matrix([[1,0],[1,2]]).det()-2)
test('index form',sp.integrate((sp.pi/L*sp.cos(sp.pi*t/L))**2-sp.sin(sp.pi*t/L)**2,(t,0,L))-L/2*(sp.pi**2/L**2-1))
ell=(a+b)/2
delta=(b-a)/2
test('parallel derivative',sp.diff(k/(1-delta*k),k)-1/(1-delta*k)**2)
test('left endpoint',(-1/a)/(1+delta/a)+1/ell)
test('right endpoint',(1/b)/(1-delta/b)-1/ell)
test('a <= b',3*ell-delta-(2*a+b))
test('b <= a',3*ell+delta-(a+2*b))
test('base monotonicity',sp.diff(-z/(a+b+a*z),z)+(a+b)/(a+b+a*z)**2)
test('T3 squared radius',(2+sp.cos(t))**2+(2+sp.sin(t))**2-9-4*(sp.sin(t)+sp.cos(t)))
test('T3 model maximum',9+4*sp.sqrt(2)-(1+2*sp.sqrt(2))**2)
for j,c in enumerate(cases,1):
    print(f'{j:2d}  OK  {c}')
print('SymPy',sp.__version__, 'verified',len(cases),'exact identities.')

