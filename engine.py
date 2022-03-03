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

