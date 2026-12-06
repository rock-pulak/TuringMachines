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
            'StepNumber'    : self.machine.step,
            'Tape'          : self.machine.tape[:],
            'Origin'        : self.machine.origin,
            'Head'          : self.machine.head,
            'Direction'     : self.machine.direction,
            'State'         : self.machine.state
        }
        return state_dict

    # Simulation
    def step(self, log_state:bool=True):
        self.machine.step()
        next_state = self._log_state()
        self.max_width = max(self.max_width, len(next_state['Tape']))
        self.max_origin_offset = max(self.max_origin_offset, next_state['Origin'])
        if log_state:
            self.log += [next_state]

    def simulate(self, max_steps:int, log_states:bool|list[int]=True):
        while not self.machine.halt and self.machine.steps < max_steps:
            self.step(log_states if isinstance(log_states, bool) else self.machine.steps+1 in log_states)
            # TODO: Handle more than just bool and list[int], same below

    def simulate_step_count(self, steps_to_simulate:int, log_states:bool|list[int]=True):
        step_count = 0
        while not self.machine.halt and step_count < steps_to_simulate:
            self.step(log_states if isinstance(log_states, bool) else self.machine.steps+1 in log_states)
            step_count += 1

    # Printing
    def string_origin_centered(self, include_head:bool=False):
        build_string = ''
        for state in self.log:
            # TODO: Clean this absolute embarrassment up
            tape = ''.join([str(i) for i in state['Tape']])
            head_repr = '' if not include_head else ('<' + state['State']) if state['Direction'] == -1 else (state['State'] + '>')
            dir_offset = (1 - state['Direction']) // -2
            tape_text =  '$' + tape[:state['Head'] + dir_offset] + head_repr + tape[state['Head'] + dir_offset:] + '$'
            head_width = len(head_repr)
            tape_offset = self.max_origin_offset - state['Origin'] #+ (head_width if state['Head']+dir_offset > state['Origin'] else 0)
            build_string += ' '*tape_offset + tape_text + '\n'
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
    machine.simulate(max_steps=1000)
    runtime = time.time() - start
    print(machine.string_origin_centered(include_head =True))
    print(runtime)