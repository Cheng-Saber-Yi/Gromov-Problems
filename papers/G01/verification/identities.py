"""Local algebra for the manuscript. Requires SymPy. No file input or network.
These checks do not prove the analytic, topological or global geometric steps.
"""
import sympy as s

nchecks=0
def check(name,*differences):
    global nchecks
    for b in differences:
        for e in (list(b) if isinstance(b,s.MatrixBase) else [b]):
            d=s.factor(s.trigsimp(s.expand_trig(s.expand(e))))
            if d!=0 and s.simplify(d)!=0:
                raise AssertionError((name,d))
    nchecks+=1
    print(f"{nchecks:02d} OK  {name}")

r,h,k,z,theta=s.symbols('r h k z theta',real=True)
a,b=s.symbols('a b',positive=True)
d=a+b
m=s.symbols('m',positive=True)
lo,hi=s.Rational(1,2),s.Rational(9,2)
check("Squared length of the tube",
      (d+m*z)**2+m**2*(1-z**2)-(d*d+m*m+2*d*m*z))
B=-z/(d+m*z)
check("Base curvature and endpoints",s.diff(B,z)+d/(d+m*z)**2,B.subs(z,-1)-1/(d-m),B.subs(z,1)+1/(d+m))
check("Barrier at |F|=1",1-r-(1-r**2)/2-(1-r)**2/2)
check("Speed from support in the equality region",2*h-(h-s.Rational(3,2))**2-(h-lo)*(hi-h))
check("Hessian of the constant offset at X=0", (1-k)*(1+k)-(1-k*k))
u,v=s.Matrix([1,0]),s.Matrix([0,1])
normal=-s.cos(theta)*u+s.sin(theta)*v
F=2*u+normal
h0=F.dot(F)/2
support=F.dot(normal)
T=F.diff(theta)
check("Unit tangent and acceleration",T.dot(T)-1,T.dot(normal),T.diff(theta)+normal)
check("The two offsets",F-normal-2*u,(F+normal).dot(F+normal)-8*(1-s.cos(theta)))
check("Meridian height, support and direction",h0-(s.Rational(5,2)-2*s.cos(theta)),
      support-(h0-s.Rational(3,2)),F-support*normal-2*s.sin(theta)*T)
check("Gradient speed and limiting heights",s.diff(h0,theta)**2-(h0-lo)*(hi-h0),
      h0.subs(theta,0)-lo,h0.subs(theta,s.pi)-hi)
U,V=s.Matrix(s.symbols('u:4')),s.Matrix(s.symbols('v:4'))
fr=(2-s.cos(theta))*U+s.sin(theta)*V
nr=-s.cos(theta)*U+s.sin(theta)*V
A=fr.dot(fr+nr)
check("Right derivative in Lemma 4.2",A.subs(theta,0),s.diff(A,theta).subs(theta,0)-2*U.dot(V))
check("Inward tangents on the two faces",T.subs(theta,0)-v,-T.subs(theta,s.pi)-v)
kh=s.cos(theta)/(2-s.cos(theta))
check("Horizontal curvatures and Hessian at the ends",kh.subs(theta,0)-1,kh.subs(theta,s.pi)+s.Rational(1,3),
      (1+support*kh).subs(theta,0),(1+support*kh).subs(theta,s.pi),
      (1-support).subs(theta,0)-2,(1-support).subs(theta,s.pi)+2)
x,L=s.symbols('x L',positive=True)
f=s.sin(s.pi*x/L)
check("Index form on a spherical segment",
      s.integrate(f.diff(x)**2-f**2,(x,0,L))-L*((s.pi/L)**2-1)/2)
t=(b-a)/2
ell=d/2
khat=k/(1-t*k)
check("Transformed curvatures",s.diff(khat,k)-1/(1-t*k)**2,khat.subs(k,-1/a)+1/ell,khat.subs(k,1/b)-1/ell)
for small,eps in ((a,1),(b,-1)):
    check("Radius and equality with smaller radius "+str(small),
          3*ell-eps*t-(d+small),ell-eps*t-small,2*ell-d)
c=1/(2*s.sqrt(2)-1)
check("Three-torus normalization",2+1/c-(1+2*s.sqrt(2)))
print(nchecks,"groups verified. These are local identities only.")
