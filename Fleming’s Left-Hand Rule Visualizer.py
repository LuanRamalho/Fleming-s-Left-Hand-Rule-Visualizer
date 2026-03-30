import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Cria a figura
fig = plt.figure()
ax = fig.add_subplot(projection='3d')

# Cria os vetores (quiver) partindo da origem (0,0,0)
# Parâmetros: x, y, z, u, v, w (origem e direção)
ax.quiver(0, 0, 0, 1, 0, 0, color='red')   # Eixo X
ax.quiver(0, 0, 0, 0, 1, 0, color='blue')  # Eixo Y
ax.quiver(0, 0, 0, 0, 0, 1, color='green') # Eixo Z

# Adiciona os textos explicativos nas extremidades dos vetores
ax.text(1, 0, 0, "Current (I)")
ax.text(0, 1, 0, "Field (B)")
ax.text(0, 0, 1, "Force (F)")

# Define o título do gráfico
plt.title("Fleming's Left Hand Rule")

# Exibe o gráfico
plt.show()