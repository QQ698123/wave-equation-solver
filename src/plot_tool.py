import matplotlib.pyplot as plt
import imageio
import os
import numpy as np

class PlotTool:
    @staticmethod
    def plot_1d_gif(record,x_grid,save_path):
        frames=[]
        fig,ax=plt.subplots(figsize=(8,4))
        for u in record:
            ax.clear()
            ax.plot(x_grid,u,"b")
            ax.set_ylim(-1.2,1.2)
            ax.set_xlabel("x")
            ax.set_ylabel("Displacement u")
            fig.canvas.draw()
            frame=np.array(fig.canvas.buffer_rgba())
            frames.append(frame)
        plt.close()
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        imageio.mimsave(save_path,frames,fps=12)

    @staticmethod
    def plot_2d_gif(record,X,Y,save_path):
        frames=[]
        fig,ax=plt.subplots(figsize=(6,6))
        for u in record:
            ax.clear()
            cf=ax.contourf(X,Y,u,cmap="coolwarm",vmin=-1,vmax=1)
            fig.canvas.draw()
            frame = np.array(fig.canvas.buffer_rgba())
            frames.append(frame)
        plt.close()
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        imageio.mimsave(save_path,frames,fps=12)