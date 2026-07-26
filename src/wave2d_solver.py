import numpy as np
import warnings
from src.base_solver import BaseWaveSolver

class Wave2DSolver(BaseWaveSolver):
    def __init__(self,c,x_min,x_max,nx,y_min,y_max,ny,t_max,dt):
        super().__init__(c,x_min,x_max,nx,t_max,dt)
        self._y_min=y_min
        self._y_max=y_max
        self._ny=ny
        self._dy=(y_max-y_min)/(ny-1)
        # 二维专属CFL校验
        cfl_2d=self._c*self._dt*np.sqrt(1/(self._dx**2)+1/(self._dy**2))
        if cfl_2d>1.0:
            warnings.warn(f"二维CFL不满足,cfl={cfl_2d:.2f}，仿真易发散", UserWarning)

    def solve(self):
        x=np.linspace(self._x_min,self._x_max,self._nx)
        y=np.linspace(self._y_min,self._y_max,self._ny)
        X,Y=np.meshgrid(x,y)
        u_prev=self._init_func(X,Y)
        u_curr=u_prev+self._dt*self._init_vel_func(X,Y)
        # 四边Dirichlet边界
        u_prev[[0, -1],:]=0
        u_prev[:,[0, -1]]=0
        u_curr[[0, -1],:]=0
        u_curr[:,[0, -1]]=0
        self.save_result(u_prev)
        self.save_result(u_curr)
        rx=(self._c*self._dt/self._dx)**2
        ry=(self._c*self._dt/self._dy)**2
        for _ in range(self._nt-2):
            u_next=np.zeros_like(u_curr)
            u_next[1:-1,1:-1]=2*u_curr[1:-1,1:-1]-u_prev[1:-1,1:-1]\
                +rx*(u_curr[2:,1:-1]-2*u_curr[1:-1,1:-1]+u_curr[:-2,1:-1])\
                +ry*(u_curr[1:-1,2:]-2*u_curr[1:-1,1:-1]+u_curr[1:-1,:-2])
            u_next[[0,-1],:]=0
            u_next[:,[0,-1]]=0
            self.save_result(u_next)
            u_prev,u_curr=u_curr,u_next
        return self._u_record,X,Y