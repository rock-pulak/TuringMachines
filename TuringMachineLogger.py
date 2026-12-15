from TuringMachine import *

# TODO: Refactor in order to work with different computing models
class TuringMachineLogger:
    def __init__(self, machine_def_string:str):
        self.machine = TuringMachine(machine_def_string)
        self.log =  {0: self.machine.log_state()}
        self.max_origin_offset = 0

    # Simulation
    def step(self, log_state:bool=True):
        self.machine.step()
        next_state = self.machine.log_state()
        self.max_origin_offset = max(self.max_origin_offset, next_state['Origin'])
        if log_state:
            self.log[self.machine.step_count] = next_state

    def simulate(self, max_steps:int, log_states:bool|list[int]=True):
        while not self.machine.halt and self.machine.step_count < max_steps:
            self.step(log_states if isinstance(log_states, bool) else self.machine.step_count + 1 in log_states)
            # TODO: Handle more than just bool and list[int], same below

    def simulate_step_count(self, steps_to_simulate:int, log_states:bool|list[int]=True):
        step_count = 0
        while not self.machine.halt and step_count < steps_to_simulate:
            self.step(log_states if isinstance(log_states, bool) else self.machine.step_count + 1 in log_states)
            step_count += 1

    # Display
    # TODO: Rewrite using flags for things like centered_on_origin, centered_on_head, etc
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

if __name__ == "__main__":
    import time

    # Choose a turing machine to analyze
    machine_list = open('BB6_holdouts_608.txt').read().splitlines()
    machine = TuringMachineLogger(machine_list[1].split(' ')[-1])

    # Print the standard format definition and transition table
    print(machine.machine.standard_form)
    print(machine.machine.transition_table)

    # Simulate the machine for 10k steps
    start = time.time()
    machine.simulate(max_steps=1000)
    end = time.time()
    runtime = time.time() - start
    print(machine.string_origin_centered(include_head =True))
    print(machine.max_origin_offset)
    print(runtime)