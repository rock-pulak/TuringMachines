from TuringMachine import *
class TuringMachineLogger:
    def __init__(self, machine:str):
        self.machine = TuringMachine(machine)
        self.log =  {0: self._log_state()}
        self.max_width = 0
        self.max_origin_offset = 0
        # TODO: reconsider what I need max_width for

    def _log_state(self):
        state_dict = {
            'StepNumber'    : self.machine.step_count,
            'Tape'          : list(self.machine.tape),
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
    def _tape_string(self, log_entry:int, include_head:bool=False) -> str:
        if log_entry not in self.log:
            return None

        # get representation of the seen symbol
        tape = log_entry['Tape']
        # TODO: Fix type hinting here, the interpeter dislikes this despite the execution being fine
        head = log_entry['Head']
        symbol = '' if not 0 <= head < len(tape) else tape[head]
        state = log_entry['State']
        direction = log_entry['Direction']
        head_repr = [f'{symbol}<{state}', '', f'{state}>{symbol}'][direction + 1] if include_head else str(symbol)

        pre_tape = '$' + ('' if head == -1 else ''.join(str(x) for x in tape[:head]))
        post_tape = ''.join(str(x) for x in tape[head + 1:]) + '$'
        return pre_tape + head_repr + post_tape

    def string_origin_centered(self, include_head:bool=False):
        build_string = ''
        for k, log_entry in self.log.items():

            tape_offset = self.max_origin_offset - log_entry['Origin']

            build_string += ' '*tape_offset + self._tape_string(k) + '\n'
        return build_string[:-1]

if __name__ == "__main__":
    import time

    # Choose a turing machine to analyze
    machine_list = open('BB6_holdouts_608.txt').read().splitlines()
    machine = TuringMachineLogger(machine_list[0].split(' ')[-1])

    # Print the standard format definition and transition table
    print(machine.machine.standard_form)
    print(machine.machine.transition_table)

    # Simulate the machine for 10k steps
    start = time.time()
    machine.simulate(max_steps=10000)
    end = time.time()
    runtime = time.time() - start
    print(machine.string_origin_centered(include_head =True))
    print(runtime)