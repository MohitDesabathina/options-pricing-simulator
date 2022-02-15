import numpy as np
import pytest
from monitoring import schedules


def test_touch_and_recovery():
    paths=np.full((12,4),100.)
    for i,month in enumerate([1,3,6,12]):
        paths[month-1,i]=75
    payoff=np.array([1.,2.,3.,4.])
    d=schedules(paths,100,75,payoff)
    np.testing.assert_allclose(d["Hit share"],[.25,.5,.75,1])
    np.testing.assert_allclose(d["Removed value"],[1,1.75,2.25,2.5])
    np.testing.assert_allclose(d["Removed value"]+d["Surviving price"],2.5)
    assert d["Paired SE"].iloc[0]==pytest.approx(1)
    assert (schedules(paths,75,75,payoff)["Surviving price"]==0).all()
    with pytest.raises(ValueError):
        schedules(paths[:-1],100,75,payoff)
