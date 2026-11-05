from calculator import add, sub, multiply, divide

def test_add():
	assert add(2,3) ==5

def test_divide():
	assert divide(6,2) == 3

def test_sub():
	assert sub(5,3) == 2

def test_multiply():
	assert multiply(2,10) == 20

def test_divide_uneven():
	##arrange
	a=9
	b=2
	##act
	result = divide(a,b)
	assert result == 4.5

