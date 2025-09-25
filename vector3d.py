class Vector3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def magnitude(self):
        return (self.x**2 + self.y**2 + self.z**2)**0.5

    def add(self, v):
        return Vector3D(self.x + v.x, self.y + v.y, self.z + v.z)

v1 = Vector3D(1, 2, 3)
v2 = Vector3D(4, 5, 6)
v3 = v1.add(v2)
print("Magnitude of v1:", v1.magnitude())
print("Sum vector:", v3.x, v3.y, v3.z)
