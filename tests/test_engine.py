import pytest
from engine import *

def test_known():
    a=(60,65,.08,.30,.25)
    assert bs(*a,call=True)==pytest.approx(2.1334,abs=.0001)
    assert bs(*a,call=True)-bs(*a)==pytest.approx(60-65*np.exp(-.02))
    with pytest.raises(ValueError):
        bs(1,1,0,0,1)

def test_convergence():
    exact,rows,x,d=simulate(monitor=True)
    assert d["Surviving price"].iloc[-1]==pytest.approx(x.Price["Down and out"])
    assert d["Surviving price"].is_monotonic_decreasing
    np.testing.assert_allclose(d["Removed value"]+d["Surviving price"],x.Price["Same-path European"])
    for method in ['Tree','Implicit']:
        errors=rows[rows.Method==method].Error.abs().to_numpy()
        assert errors[-1]<errors[0] and errors[-1]<.03
    m=rows.iloc[-1]
    assert abs(m.Error)<4*m.SE
    assert x.Price['American tree']>=exact
    assert abs(x.Price['Monthly LSM']-x.Price['American tree'])<.35
    assert 0<x.Price['Down and out']<x.Price['Same-path European']
    assert 0<x.Price['Monthly Asian']<100

