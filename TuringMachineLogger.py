from TuringMachine import *
class TuringMachineLogger:
    def __init__(self, machine:str):
        self.machine = TuringMachine(machine)
        self.log =  [self._log_state()]
        self.max_width = 0
        self.max_origin_offset = 0
        # TODO: reconsider what I need max_width for

    def _log_state(self):
        state_dict = {
            'Tape'      : self.machine.tape[:],
            'Origin'    : self.machine.origin,
            'Head'      : self.machine.head,
            'Direction' : self.machine.direction,
            'State'     : self.machine.state
        }
        return state_dict

    def step(self, skip_logging:bool=False):
        self.machine.step()
        next_state = self._log_state()
        self.max_width = max(self.max_width, len(next_state['Tape']))
        self.max_origin_offset = max(self.max_origin_offset, next_state['Origin'])
        if not skip_logging:
            self.log += [next_state]

    def skip(self):
        self.machine.step()

    def simulate(self, max_steps:int):
        while not self.machine.halt and self.machine.steps < max_steps:
            self.step()

    def string_origin_centered(self):
        build_string = ''
        for state in self.log:
            build_string += ' '*(self.max_origin_offset - state['Origin']) + ''.join([str(i) for i in state['Tape']]) + '\n'
        return build_string

if __name__ == "__main__":
    import time

    # Choose a turing machine to analyze
    machine_list = open('BB6_holdouts_608.txt').read().splitlines()
    machine = TuringMachineLogger(machine_list[0].split(' ')[-1])

    # Print the standard format definition and transition table
    print(machine.machine.StandardForm)
    print(machine.machine.TransitionTable)

    # Simulate the machine for 10k steps
    start = time.time()
    print(machine.machine)
    machine.simulate(max_steps=1000)
    runtime = time.time() - start
    print(machine.string_origin_centered())
    print(runtime)