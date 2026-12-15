from abc import ABC, abstractmethod

class ComputingModel(ABC):
    @abstractmethod
    def __init__(self, machine:str):
        pass
    @abstractmethod
    def step(self):
        pass
    @abstractmethod
    def simulate(self,max_steps:int, verbose:bool=False):
        pass
    @abstractmethod
    def log_state(self):
        pass
