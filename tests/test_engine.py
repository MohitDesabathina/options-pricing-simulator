import pytest
from engine import *

def test_known():
    a=(60,65,.08,.30,.25)
    assert bs(*a,call=True)==pytest.approx(2.1334,abs=.0001)
    assert bs(*a,call=True)-bs(*a)==pytest.approx(60-65*np.exp(-.02))
    with pytest.raises(ValueError):
        bs(1,1,0,0,1)

