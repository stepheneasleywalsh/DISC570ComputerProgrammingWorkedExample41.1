class triangle:
    name = "Triangle"

    def setX(self, x):
        self.x = x

    def setY(self, y):
        self.y = y

    def setZ(self, z):
        self.z = z

    def getX(self):
        return self.x

    def getY(self):
        return self.y

    def getZ(self):
        return self.z


myTriangle = triangle()
myTriangle.setX(3)
myTriangle.setY(4)
myTriangle.setZ(5)

print("Side y is", myTriangle.getY())
