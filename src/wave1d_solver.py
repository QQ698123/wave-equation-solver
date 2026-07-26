import numpy as np
from src.base_solver import BaseWaveSolver

class Wave1DSolver(BaseWaveSolver):
    def solve(self):
        x=np.linspace(self._x_min,self._x_max,self._nx)
        # 初始化初始位移、初始速度
        u_prev=self._init_func(x)
        u_curr=u_prev+self._dt*self._init_vel_func(x)
        # Dirichlet零边界
        u_prev[0]=u_prev[-1]=0.0
        u_curr[0]=u_curr[-1]=0.0
        self.save_result(u_prev)
        self.save_result(u_curr)
        r=(self._c*self._dt/self._dx)**2
        for _ in range(self._nt-2):
            u_next=np.zeros_like(u_curr)
            # 蛙跳迭代
            u_next[1:-1]=2*u_curr[1:-1]-u_prev[1:-1]+r*(u_curr[2:]-2*u_curr[1:-1]+u_curr[:-2])
            # 边界置0
            u_next[0]=u_next[-1]=0.0
            self.save_result(u_next)
            u_prev,u_curr=u_curr,u_next
        return self._u_record,x