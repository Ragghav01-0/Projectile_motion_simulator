import matplotlib.pyplot as plt
import numpy as np

# class integration
class Projectile:
    def __init__(self, angle, vi, g = 9.81, height = 0):
        self.angle = np.radians(angle)
        self.vi = vi
        self.vix = vi* np.cos(self.angle)
        self.viy = vi * np.sin(self.angle)
        self.h = height
        self.g = g
        #Total flight time calculation including, initial y
        self.flight_time = (self.viy + np.sqrt(self.viy**2 + 2*g*self.h)) /self.g
        self.t = np.linspace(0, self.flight_time, 500)

    def trajectory(self):
        x_displacement = self.vix * self.t
        y_displacement = self.h + self.viy * self.t - 0.5 * self.g * self.t**2
        return x_displacement, y_displacement

    def validation(self):
        max_theoretical_range = self.vix * self.flight_time
        x, _ = self.trajectory()
        simulator_max_range = x[-1]
        error = abs(max_theoretical_range - simulator_max_range)/ max_theoretical_range * 100
        return error

Ball = Projectile(35, 50)
x_b, y_b = Ball.trajectory()
rock = Projectile(40, 45)
x_r, y_r = Ball.trajectory()

data_y = np.round(y_b, 3)
data_x = np.round(x_b, 3)
data_yr = np.round(y_r, 3)
data_xr = np.round(x_r, 3)

print(data_x)
print("")
print(data_y)
print(data_xr)
print("")
print(data_yr)

# visualization
plt.scatter(data_x, data_y)
plt.scatter(data_xr, data_yr)
plt.show()