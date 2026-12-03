import re
import pandas as pd
from pandas import DataFrame


class TuringMachine:
    direction_value = {'L':-1, 'R':1}
    def __init__(self, machine:str):
        # Tape
        self._tape = []
        self.origin = 0

        # Head
        self.head = 0
        self.direction = 1
        self.state = 'A'

        # Machine rules
        # TODO: use int offset for y to reduce runtime calculations
        self._def_string = machine
        self._rules = dict() # pd.DataFrame() is significantly slower
        substrings = machine.split('_')
        for i, substring in enumerate(substrings):
            t_matches = re.findall(r"([0-9]+)([LR])([A-Z]+)|---", substring)
            self._rules[chr(i + 65)] = [None if len(x) == 0 else (int(x), y, z) for x, y, z in t_matches]

        # Execution tracking
        self.steps = 0
        self.halt = False

    # TODO: slight refactoring
    def step(self):
        # Find transition rule
        seen_symbol = 0 if (self.head == -1 or self.head == len(self._tape)) else self._tape[self.head]
        transition = self._rules[self.state][seen_symbol]

        # Simulate a step if the transition is defined
        if transition:
            written_symbol, direction, next_state = transition

            # Write to tape
            if self.head == -1:
                self._tape = [written_symbol] + self._tape
                self.head += 1
                self.origin += 1
            elif self.head == len(self._tape):
                self._tape += [written_symbol]
            self._tape[self.head] = written_symbol

            # Move Head
            self.direction = direction
            self.head += TuringMachine.direction_value[self.direction]

            # Transition to next state
            self.state = next_state
        else:
            self.halt = True
        if self.halt:
            return False

        # Track steps taken
        self.steps+=1

        # Halt if transition is undefined
        return not self.halt

    # TODO: Tweak this to save tape history, or to interface with something that does. Maybe as an __iter__?
    def simulate(self, max_steps:int, verbose:bool=False):
        while not self.halt and self.steps < max_steps:
            self.step()
            if verbose:
                print(self)

    def __str__(self):
        tape = ''.join([str(i) for i in self._tape])
        head_repr = ('<' + self.state) if self.direction == 'L' else (self.state + '>')
        dir_offset = 1 if self.direction == 'L' else 0
        return '$' + tape[:self.head+dir_offset] + head_repr + tape[self.head+dir_offset:] + '$'

    @property
    def StandardForm(self):
        return self._def_string

    @property
    def TransitionTable(self):
        return pd.DataFrame(self._rules).T.map(lambda x: '---' if not x else ''.join([str(i) for i in x]))

if __name__ == '__main__':
    import time

    # Choose a turing machine to analyze
    machine_list = open('BB6_holdouts_608.txt').read().splitlines()
    machine = TuringMachine(machine_list[0])

    # Print the standard format definition and transition table
    print(machine.StandardForm)
    print(machine.TransitionTable)

    # Simulate the machine for 10k steps
    start = time.time()
    print(machine)
    machine.simulate(max_steps=1000, verbose=True)
    print(time.time() - start)