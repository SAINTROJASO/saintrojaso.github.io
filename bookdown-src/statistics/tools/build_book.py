from pathlib import Path
import json, math, itertools, numpy as np
from scipy import stats
D=Path(__file__).resolve().parent.parent; L=D/'labs'; L.mkdir(exist_ok=True)
def par(label,lo,hi,step,default): return dict(label=label,values=[round(lo+i*step,8) for i in range(round((hi-lo)/step)+1)],default=default)
P={
'normal':('Normal',False,[par('Mean μ',-4,4,1,0),par('Standard deviation σ',.5,3,.25,1)],lambda a,b:stats.norm(a,b),(-14,14),1,'norm','mean=0, sd=1'),
'standard-normal':('Standard normal',False,[],lambda:stats.norm(),(-4.5,4.5),1,'norm','mean=0, sd=1'),
'bernoulli':('Bernoulli',True,[par('Probability p',.05,.95,.05,.5)],lambda p:stats.bernoulli(p),(0,1),0,'binom','size=1, prob=.5'),
'binomial':('Binomial',True,[par('Trials n',5,50,5,20),par('Probability p',.05,.95,.05,.7)],lambda n,p:stats.binom(int(n),p),(0,50),14,'binom','size=20, prob=.7'),
'geometric':('Geometric',True,[par('Probability p',.1,.9,.05,.3)],lambda p:stats.geom(p,loc=-1),(0,45),3,'geom','prob=.3'),
'poisson':('Poisson',True,[par('Expected count λ',.5,15,.5,4)],lambda a:stats.poisson(a),(0,36),5,'pois','lambda=4'),
'negative-binomial':('Negative binomial',True,[par('Mean μ',2,14,1,6),par('Size r',1,10,1,3)],lambda m,r:stats.nbinom(r,r/(r+m)),(0,60),6,'nbinom','size=3, mu=6'),
'exponential':('Exponential',False,[par('Rate λ',.25,2,.25,.5)],lambda a:stats.expon(scale=1/a),(0,20),3,'exp','rate=.5'),
'gamma':('Gamma',False,[par('Shape α',.5,6,.5,2),par('Rate β',.5,3,.25,1)],lambda a,b:stats.gamma(a,scale=1/b),(0,25),3,'gamma','shape=2, rate=1'),
'weibull':('Weibull',False,[par('Shape k',.5,3,.25,1.5),par('Scale s',1,5,.5,3)],lambda a,b:stats.weibull_min(a,scale=b),(0,30),3,'weibull','shape=1.5, scale=3'),
'uniform':('Uniform',False,[par('Lower bound a',-3,0,.5,0),par('Upper bound b',1,6,.5,4)],lambda a,b:stats.uniform(a,b-a),(-4,7),2,'unif','min=0, max=4'),
'lognormal':('Lognormal',False,[par('Log mean μ',-1,1.5,.25,0),par('Log SD σ',.25,1.25,.25,.5)],lambda a,b:stats.lognorm(b,scale=math.exp(a)),(0,35),2,'lnorm','meanlog=0, sdlog=.5'),
'beta':('Beta',False,[par('Shape α',.5,5,.5,2),par('Shape β',.5,5,.5,2)],lambda a,b:stats.beta(a,b),(0,1),.5,'beta','shape1=2, shape2=2'),
'student-t':("Student's t",False,[par('Degrees of freedom ν',1,30,1,5)],lambda a:stats.t(a),(-7,7),2,'t','df=5'),
'chi-squared':('Chi-squared',False,[par('Degrees of freedom ν',1,20,1,5)],lambda a:stats.chi2(a),(0,40),6,'chisq','df=5'),
'f':('F',False,[par('Numerator df d₁',1,12,1,5),par('Denominator df d₂',2,24,2,10)],lambda a,b:stats.f(a,b),(0,10),2,'f','df1=5, df2=10')}
def val(x): return round(float(x),8) if np.isfinite(x) else None
def arr(x): return [val(t) for t in x]
def fmt(x): return 'undefined' if np.isnan(x) else ('∞' if np.isinf(x) else f'{x:.4g}')
def gridspec(id):
 title,disc,params,ctor,domain,cutoff,rf,args=P[id]
 x=np.arange(domain[0],domain[1]+1) if disc else np.linspace(*domain,301)
 if not disc: x=np.unique(np.round(np.r_[x,cutoff,*(p['values'] for p in params if id=='uniform')],8))
 states=[]
 for a in itertools.product(*(p['values'] for p in params)):
  rv=ctor(*a); dens=rv.pmf(x) if disc else rv.pdf(x); cdf=rv.cdf(x)
  mean,var=rv.stats(moments='mv'); mass=rv.cdf(x[-1])- (rv.cdf(x[0]-1) if disc else rv.cdf(x[0]))
  if id=='student-t' and a[0]<=1: mean=float('nan'); var=float('nan')
  if id=='f' and a[1]<=2: mean=float('inf'); var=float('nan')
  states.append(dict(p=a,y=arr(dens),c=arr(cdf),mean=fmt(mean),variance=fmt(var),mass=val(mass)))
 return dict(id=id,title=title,discrete=disc,params=params,x=arr(x),states=states,cutoff=cutoff)
if __name__=='__main__':
 for id in P: (L/(id+'.json')).write_text(json.dumps(gridspec(id),separators=(',',':'),ensure_ascii=False))
