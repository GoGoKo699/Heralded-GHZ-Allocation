from itertools import product
from fractions import Fraction as F

def test_forcing():
    law = {(x,y): F(3 if x == y else 1, 8) for x,y in product(range(2),repeat=2)}
    for table in product(range(2),repeat=4):
        old = sum(p*(table[2*x+y] != x*y) for (x,y),p in law.items())
        forced = sum(p*(table[2*x+1] != x) for (x,y),p in law.items())
        assert forced <= 4*old
    assert law[0,1] / (law[0,1]+law[0,0]) == F(1,4)

if __name__ == "__main__":
    test_forcing()
    print("All binary decision tables checked.")
