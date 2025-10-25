import numpy as np


a = 2.493
b = 0.911
c = 137.7
d = 62.3

print(np.degrees(a))
print(np.degrees(b))
print(np.radians(c))
print(np.radians(d))
print()
print("Taulukko tehtävä")
print()
A = np.array([30, 45, 60, 90, 120, 135, 150, 180, 270, 360])

for i in A:
    print(np.radians(i))
print()
print("Hypotenuusan pituus")
print()
print(np.sqrt(1.6**2 + 2.3**2))