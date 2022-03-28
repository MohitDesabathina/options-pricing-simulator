from time import perf_counter_ns
import math
import numpy as np
import pandas as pd
from scipy.special import ndtr
from scipy.linalg import solve_banded
from numba import njit

def bs(s,k,r,v,t,call=False):
    if not (min(s,k,v,t)>0 and np.isfinite([s,k,r,v,t]).all()):
        raise ValueError
    a=v*np.sqrt(t)
    d=(np.log(s/k)+r*t)/a+a/2
    z=1 if call else -1
    return z*(s*ndtr(z*d)-k*np.exp(-r*t)*ndtr(z*(d-a)))

@njit(cache=True)
def tree(s,k,r,v,t,n,american):
    dt=t/n
    u=math.exp(v*math.sqrt(dt))
    p=(math.exp(r*dt)-1/u)/(u-1/u)
    if not 0<p<1:
        raise ValueError("Refine the tree")
    disc=math.exp(-r*dt)
    values=np.empty(n+1)
    for j in range(n+1):
        values[j]=max(k-s*u**(2*j-n),0.)
    for step in range(n-1,-1,-1):
        price=s/u**step
        for j in range(step+1):
            val=disc*((1-p)*values[j]+p*values[j+1])
            values[j]=max(k-price,val) if american else val
            price*=u*u
    return values[0]

def implicit(s,k,r,v,t,n):
    # Backward Euler on [0,4K], time-zero boundary K exp(-r tau).
    dt=t/n
    grid=np.linspace(0,4*k,4*n+1)
    j=np.arange(1,4*n)
    left=-.5*dt*(v*v*j*j-r*j)
    right=-.5*dt*(v*v*j*j+r*j)
    ab=np.array([np.r_[0,right[:-1]],1+dt*(v*v*j*j+r),np.r_[left[1:],0]])
    y=np.maximum(k-grid[1:-1],0)
    for i in range(1,n+1):
        y[0]-=left[0]*k*np.exp(-r*i*dt)
        y=solve_banded((1,1),ab,y)
    return np.interp(s,grid[1:-1],y)

def sample(seed,s,k,r,v,t,n,steps):
    dt=t/steps
    z=np.random.default_rng(seed).normal(size=(steps,n))
    return s*np.exp(((r-.5*v*v)*dt+v*np.sqrt(dt)*z).cumsum(0))

def stat(y):
    return float(y.mean()),float(y.std(ddof=1)/np.sqrt(len(y)))

def lsm(train,test,s,k,r,t):
    if train.shape!=test.shape or np.shares_memory(train,test):
        raise ValueError
    d=np.exp(-r*t/len(train))
    cash=np.maximum(k-train[-1],0)
    realized=np.maximum(k-test[-1],0)
    for i in range(len(train)-2,-1,-1):
        cash*=d
        realized*=d
        mask=train[i]<k
        if mask.sum()<10:
            continue
        x=train[i,mask]/k
        fit=np.linalg.lstsq(np.column_stack([np.ones(len(x)),x,x*x]),cash[mask],rcond=None)[0]
        for paths,book in [(train,cash),(test,realized)]:
            x=paths[i]/k
            payoff=k-paths[i]
            exercise=(payoff>0)&(payoff>fit[0]+x*(fit[1]+fit[2]*x))
            book[exercise]=payoff[exercise]
    if k-s>=cash.mean()*d:
        return max(k-s,0.),0.
    return stat(realized*d)

