import numpy as np
import matplotlib.pyplot as plt


nom=['soleil','mercure','venus','terre','mars','jupiter','saturne','uranus','neptune','pluton'] #Liste des .txt que l'on va importer

i=0
j=0
distance = np.zeros((10,300000))

E,p,L = np.loadtxt('energies_10.txt',delimiter=',',unpack=True)

temps = np.loadtxt('temps_10.txt',unpack=True)


with open('distance_10.txt','r') as fichier:
    for ligne in fichier:
        
        distance[i,j]=ligne
        i+=1
        if i == 10:
            i = 0
            j+=1
            


fig1 = plt.figure("Orbites des planètes internes")
ax1 = plt.axes(projection='3d')

fig2 = plt.figure("Orbites des planètes externes")
ax2 = plt.axes(projection='3d')

fig3 = plt.figure()
ax3 = plt.axes()

fig4 = plt.figure("Distance  des planètes externes")
ax4= plt.axes()

for j in range (1,5): # Boucle sur les planètes internes (en excluant le Soleil)
    x,y,z=np.loadtxt(nom[j]+'_10.txt',delimiter = ',',unpack=True)
    ax1.set_title('Orbite des planètes internes (en U.A)')
    ax1.plot3D(x,y,z, label = nom[j])
    ax1.set_zlim(-0.5,0.5)
    ax1.view_init(elev=90,azim=0,roll=0) # Permet de modifier l'angle de vue des orbites
    ax1.grid(False)
    r = distance[j,:]
    ax1.legend()
    
    ax3.plot(temps,r,label = nom[j])
    ax3.set_xlabel('Temps (en jours)')
    ax3.set_ylabel('Distance (en UA)')
    ax3.set_title("Évolution de la distance au soleil des planètes internes")
    ax3.legend()

for j in range (6,10): # Boucle sur les planètes externes
    x,y,z=np.loadtxt(nom[j]+'_10.txt',delimiter = ',',unpack=True)
    ax2.set_title('Orbite des planètes externes (en U.A)')
    ax2.plot3D(x,y,z, label = nom[j])
    #ax2.view_init(elev=90,azim=0,roll=0) # Permet de modifier l'angle de vue des orbites
    ax2.grid(False)
    ax2.legend()
    
    r = distance[j,:]
    ax4.plot(temps,r,label = nom[j])
    ax4.set_xlabel('Temps (en jours)')
    ax4.set_ylabel('Distance (en UA)')
    ax4.set_title("Évolution de la distance au soleil des planètes externes")
    ax4.legend()


fig5 = plt.figure("Énergie mécanique du système solaire")
ax5 = plt.axes()
ax5.plot(temps, E)
ax5.set_title("Évolution de l'énergie mécanique totale du système solaire")

fig6 = plt.figure("Impulsion du système solaire")
ax6 = plt.axes()
ax6.plot(temps, p)
ax6.set_title("Évolution de l'impulsion totale du système solaire")



for j in range (1,7):
    theta , t= np.loadtxt(nom[j]+'_perihelie.txt',delimiter=',',unpack=True)
    plt.figure(7)
    plt.plot(t,-theta, label = nom[j])
    plt.title("Avancée du périhélie des différentes planètes")
    plt.legend()