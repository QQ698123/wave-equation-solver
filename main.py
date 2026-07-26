from src.solver_factory import SolverFactory
from src.plot_tool import PlotTool
import numpy as np

if __name__=="__main__":
    #一维仿真测试
    solver_1d=SolverFactory.create_solver(
        dim=1,
        c=2.0,
        x_min=0,x_max=1,nx=200,
        t_max=1.5, dt=0.001
    )
    # 初始条件：高斯脉冲
    def init1d(x):
        return np.exp(-((x-0.5)/0.08)**2)
    def vel1d(x):
        return np.zeros_like(x)
    solver_1d.set_initial_func(init1d)
    solver_1d.set_initial_vel_func(vel1d)
    rec1d,x1d=solver_1d.solve()
    PlotTool.plot_1d_gif(rec1d,x1d,"data/movie_1d.gif")

    #二维仿真测试
    solver_2d=SolverFactory.create_solver(
        dim=2,
        c=1.5,
        x_min=0,x_max=1,nx=120,
        y_min=0,y_max=1,ny=120,
        t_max=1.2,dt=0.001
    )
    def init2d(X,Y):
        return np.exp(-(((X-0.5)/0.08)**2+((Y-0.5)/0.08)**2))
    def vel2d(X,Y):
        return np.zeros_like(X)
    solver_2d.set_initial_func(init2d)
    solver_2d.set_initial_vel_func(vel2d)
    rec2d,X2d,Y2d=solver_2d.solve()
    PlotTool.plot_2d_gif(rec2d,X2d,Y2d,"data/movie_2d.gif")
    print("仿真完成,动画已保存至data文件夹")