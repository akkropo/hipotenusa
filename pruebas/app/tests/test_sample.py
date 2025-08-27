from app.calculate import calcular_hipotenusa

def test_hipotenusa_3_4_5():
    assert calcular_hipotenusa(3, 4) == 5.0
