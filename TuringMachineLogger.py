from TuringMachine import *

import numpy as np
from PIL import Image

# TODO: Refactor in order to work with different computing models
class TuringMachineLogger:
    def __init__(self, machine_def_string:str):
        self.machine = TuringMachine(machine_def_string)
        self.log =  {0: self.machine.log_state()}
        self.max_origin_offset = 0
        self.max_width = 0

    # Simulation
    def step(self, log_state:bool=True):
        self.machine.step()
        next_state = self.machine.log_state()
        self.max_width = max(self.max_width, len(next_state['Tape']))
        self.max_origin_offset = max(self.max_origin_offset, next_state['Origin'])
        if log_state:
            self.log[self.machine.step_count] = next_state

    # TODO: Log if specific tape section exists
    def simulate(self, max_steps:int, log_states:bool|list[int]=True):
        while not self.machine.halt and self.machine.step_count < max_steps:
            if isinstance(log_states, bool):
                self.step(log_states)
            elif isinstance(log_states, list):
                self.step(self.machine.step_count + 1 in log_states)
            #

    def simulate_step_count(self, steps_to_simulate:int, log_states:bool|list[int]=True):
        step_count = 0
        while not self.machine.halt and step_count < steps_to_simulate:
            self.step(log_states if isinstance(log_states, bool) else self.machine.step_count + 1 in log_states)
            step_count += 1

    # Display
    def _tape_string(self, log_entry:int, include_head:bool=False) -> str|None:
        if log_entry not in self.log:
            return None

        # get representation of the seen symbol
        tape = self.log[log_entry]['Tape']
        head = self.log[log_entry]['Head']
        state = self.log[log_entry]['State']
        direction = self.log[log_entry]['Direction']

        symbol = '' if not 0 <= head < len(tape) else tape[head]
        head_repr = [f'{symbol}<{state}', '', f'{state}>{symbol}'][direction + 1] if include_head else str(symbol)

        pre_tape = '$' + ('' if head == -1 else ''.join(str(x) for x in tape[:head]))
        post_tape = ''.join(str(x) for x in tape[head + 1:]) + '$'
        return pre_tape + head_repr + post_tape

    def string_origin_centered(self, include_head:bool=False):
        build_string = ''
        for k, log_entry in self.log.items():

            tape_offset = self.max_origin_offset - log_entry['Origin']
            tape_string = self._tape_string(k, include_head=include_head)

            build_string += ' '*tape_offset + ('' if not tape_string else tape_string) + '\n'
        return build_string[:-1]

    def render_image(self):
        render_width = self.max_width+16#min(512, self.max_width)
        render_height = min(1024, len(self.log))
        canvas = np.zeros((len(self.log), self.max_width+16), dtype=np.uint8)
        for e, log_entry in enumerate(self.log.values()):
            start_index = self.max_origin_offset-log_entry['Origin']+8
            width = len(log_entry['Tape'])
            canvas[e,start_index:start_index+width] = np.array(log_entry['Tape'], dtype=np.uint8)*255
        img = Image.fromarray(canvas)
        return img.resize((render_width, render_height))



if __name__ == "__main__":
    import time

    # Choose a turing machine to analyze
    machine_list = open('BB6_holdouts_515.txt').read().splitlines()
    machine = TuringMachineLogger(machine_list[420])

    # Print the standard format definition and transition table
    print(machine.machine.standard_form)
    print(machine.machine.transition_table)

    # Simulate the machine
    start = time.time()
    machine.simulate(max_steps=2**20-1, log_states=[i**2 for i in range(2**10)])
    runtime = time.time() - start

    # Results of the simulation
    #print(machine.string_origin_centered(include_head =True))
    machine.render_image().show()
    print(runtime)