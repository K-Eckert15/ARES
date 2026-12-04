import control as ct
import matplotlib.pyplot as plt

F=ct.zpk([],[0,-1,-5],6)
print(F)

H=ct.tf([1, 2],[1])
print(H)

G=ct.feedback(F,H)
print(G)

T=ct.feedback(1,G)
print(T)
print(ct.poles(T))

ramp=ct.series(T,ct.tf([20, 0, 0],[1, 0, 0]))
print(ramp,"\n", ct.poles(ramp))