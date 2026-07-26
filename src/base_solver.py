from abc import ABC, abstractmethod
import numpy as np
import warnings

class BaseWaveSolver(ABC):
    def __init__(self,c,x_min,x_max,nx,t_max,dt):
        #保护成员变量
        self._c=c
        self._x_min=x_min
        self._x_max=x_max
        self._nx=nx
        self._dx=(x_max-x_min)/(nx-1)
        self._t_max=t_max
        self._dt=dt
        self._nt=int(round(t_max/dt))
        self._u_record=[]
        self._init_func=None
        self._init_vel_func=None
        #校验CFL稳定性
        self._check_cfl_stability()

    def _check_cfl_stability(self):
        sigma=self._c*self._dt/self._dx
        if sigma>1.0:
          warnings.warn(f"CFL条件不满足,当前sigma={sigma:.2f}，数值计算可能发散", UserWarning)

    def set_initial_func(self,func):
        self._init_func=func

    def set_initial_vel_func(self,func):
        self._init_vel_func=func

    def save_result(self,u):
        self._u_record.append(u.copy())

    @abstractmethod
    def solve(self):
        pass