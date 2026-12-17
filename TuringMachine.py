import re
import pandas as pd
from ComputingModel import ComputingModel

class TuringMachine(ComputingModel):
    def __init__(self, machine:str, tape:str|None=None, start_state:str='A', start_dir:int=1):
        # Tape
        self.tape:list[int] = [] if not tape else [int(x) for x in tape]
        self.origin:int = 0

        # Head
        self.head:int = 0
        self.direction:int = start_dir
        self.state:str = start_state

        # Machine rules
        # TODO: Re-test pd.DataFrame() because I have a hard time believing it's slower, also maybe refactor
        self._rules = dict() # pd.DataFrame() is "significantly slower"???
        substrings = machine.split('_')
        mirrored = False
        # TODO: Further input validation and rule fixing
        for i, substring in enumerate(substrings):
            t_matches = re.findall(r"([0-9]+)([LR])([A-Z]+)|---", substring)
            if i == 0 and t_matches[0][1] == 'L':
                mirrored = True
            self._rules[chr(i + 65)] = [None if len(x) == 0 else (int(x),
                                                                  {'L':1 if mirrored else -1,
                                                                   'R':-1 if mirrored else 1}[y],
                                                                  z) for x, y, z in t_matches]

        # Execution tracking
        self.step_count = 0
        self.halt = False

    def __str__(self):
        # get representation of the seen symbol
        symbol = '' if not 0 <= self.head < len(self.tape) else self.tape[self.head]
        head_repr = [f'{symbol}<{self.state}', '', f'{self.state}>{symbol}'][self.direction + 1]

        pre_tape = '$' + ('' if self.head == -1 else ''.join(str(x) for x in self.tape[:self.head]))
        post_tape = ''.join(str(x) for x in self.tape[self.head + 1:]) + '$'
        return pre_tape + head_repr + post_tape

    def step(self):
        # Find transition rule
        seen_symbol = 0 if (self.head == -1 or self.head == len(self.tape)) else self.tape[self.head]
        transition = self._rules[self.state][seen_symbol]

        # Simulate a step if the transition is defined
        if transition:
            written_symbol, direction, next_state = transition

            # Write to tape
            if self.head == -1:
                self.tape = [written_symbol] + self.tape
                self.head += 1
                self.origin += 1
            elif self.head == len(self.tape):
                self.tape += [written_symbol]
            self.tape[self.head] = written_symbol

            # Move Head
            self.direction = direction
            self.head += self.direction

            # Transition to next state
            self.state = next_state
        else:
            self.halt = True
        if self.halt:
            return False

        # Track steps taken
        self.step_count+=1

        # Halt if transition is undefined
        return not self.halt

    def simulate(self, max_steps:int, verbose:bool=False):
        while not self.halt and self.step_count < max_steps:
            self.step()
            if verbose:
                print(self)

    def log_state(self):
        state_dict = {
            'StepNumber'    : self.step_count,
            'Tape'          : list(self.tape),
            'Origin'        : self.origin,
            'Head'          : int(self.head),
            'Direction'     : self.direction,
            'State'         : self.state
        }
        return state_dict

    # OTHER DATA REPRESENTATION

    @property
    def standard_form(self):
        return '_'.join(''.join(TuringMachine._transition_repr(tr) for tr in st) for st in self._rules.values())

    @property
    def transition_table(self):
        return pd.DataFrame(self._rules).T.map(func=lambda x: TuringMachine._transition_repr(x))

    @staticmethod
    def _transition_repr(transition: tuple[int, int, str] | None):
        return '---' if not transition else ''.join([str(transition[0]),['L','-','R'][transition[1]+1],transition[2]])


if __name__ == '__main__':
    import time

    # Choose a turing machine to analyze
    machine_list = open('BB6_holdouts_515.txt').read().splitlines()
    test_machine = TuringMachine(machine_list[0])

    # Print the standard format definition and transition table
    print(test_machine.standard_form)
    print(test_machine.transition_table)

    # Simulate and console-log the machine
    print(test_machine)
    test_machine.simulate(max_steps=1000, verbose=True)