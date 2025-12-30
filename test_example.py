from calculator import add 
import pytest

def test_add():
    assert add(2,3) == 5

@pytest.mark.parametrize("x,y,expected", [
    (2,3,5),
    (0,0,0),
    (-1,1,0),
])

def test_add(x,y,expected):
    assert add(x,y) == expected

#Define fixture
@pytest.fixture
def sample_data():
    #Setup code: creating a sample list
    data =  [1,2,3,4,5]
    return data

#Use el fixture en una prueba
def test_sum(sample_data):
    #Prueba del Codigo: revisa la suma de la lista
    assert sum(sample_data) == 15

#Use el fixture en una prueba
def test_max(sample_data):
    #Prueba del Codigo: revisa la suma de la lista
    assert max(sample_data) == 5    

#Define un fixture con algunas funcionalidades elegantes
@pytest.fixture
def enhanced_data():
    print("Setting up enhanced data fixure...")
    
    #Crea la lista de numeros
    data =  [10,20,30,40,50]

    #Se genera la alteración de los datos...e.g, el doble del valor en la lista
    enhanced_data = [x * 2 for x in data]

    return enhanced_data

#Prueba de fixture enhanced
def test_sum_enhanced():
    #Revisar si la suma de enhanced_data es correcto
    assert sum(enhanced_data) == 300 #10*2 + 20*2 + 30*2 + 40*2 + 50*2