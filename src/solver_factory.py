from src.wave1d_solver import Wave1DSolver
from src.wave2d_solver import Wave2DSolver

class SolverFactory:
    @staticmethod
    def create_solver(dim,**kwargs):
        if dim==1:
            return Wave1DSolver(**kwargs)
        elif dim==2:
            return Wave2DSolver(**kwargs)
        else:
            raise ValueError("维度仅支持1或2")