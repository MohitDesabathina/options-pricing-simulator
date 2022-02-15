"""Compare discrete down-and-out monitoring rules on common test paths."""
import numpy as np
import pandas as pd


def schedules(paths, spot, barrier, vanilla):
    paths=np.asarray(paths,dtype=float)
    vanilla=np.asarray(vanilla,dtype=float)
    if (paths.shape!=(12,vanilla.size) or vanilla.ndim!=1 or vanilla.size<2
            or not np.isfinite([spot,barrier]).all() or min(spot,barrier)<=0
            or not np.isfinite(paths).all() or (paths<=0).any()
            or not np.isfinite(vanilla).all() or (vanilla<0).any()):
        raise ValueError("Expected twelve monthly observations per payoff")
    rows=[]
    for label,step in [("Maturity",12),("Semiannual",6),("Quarterly",3),("Monthly",1)]:
        hit=(spot<=barrier) | (paths[step-1::step]<=barrier).any(axis=0)
        lost=vanilla*hit
        rows.append([label,12//step,hit.mean(),(vanilla-lost).mean(),
                     lost.mean(),lost.std(ddof=1)/np.sqrt(len(lost))])
    return pd.DataFrame(rows,columns=["Schedule","Checks after inception","Hit share",
                                     "Surviving price","Removed value","Paired SE"])
