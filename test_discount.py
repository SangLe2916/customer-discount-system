from discount import giamgia
def test_tc01_vip_customer():
    assert giamgia(60000000, 2000000) == 0.1
def test_tc02_normal_customer():
    assert giamgia(30000000, 2000000) == 0
def test_tc03_near_vip_customer():
    assert giamgia(49000000, 2000000) == 0,1