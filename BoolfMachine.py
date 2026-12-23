from ComputingModel import ComputingModel


class BoolfMachine(ComputingModel):

    def __init__(self, machine:str):
        self.head:int = 0
        self.tape:list[bool] = [False]
        self.origin:int = 0
        self.instruction_register:int = 0
        self.halt:bool = False
        self.instructions:str = machine
        self.step_count:int = 0

    def __str__(self):
        i = self.instructions[:self.instruction_register] + '|' + self.instructions[self.instruction_register:]
        s = ''.join(['*' if t else '_' for t in self.tape])
        return i + '\t' + s[:self.head] + '>' + s[self.head:]

    def step(self):
        if self.halt:
            return
        while self.instruction_register < len(self.instructions) and self.instructions[self.instruction_register] not in '[<*>]':
            self.instruction_register += 1
        if self.instruction_register == len(self.instructions):
            self.halt = True
            return
        inst = self.instructions[self.instruction_register]
        if inst == '<':
            if self.head:
                self.head -= 1
            else:
                self.tape = [False] + self.tape
        elif inst == '>':
            if self.head==len(self.tape)-1:
                self.tape += [False]
            self.head += 1
        elif inst == '*':
            self.tape[self.head] ^= True
        elif inst == '[':
            if not self.tape[self.head]:
                depth = 1
                while depth:
                    self.instruction_register += 1
                    if self.instructions[self.instruction_register] == ']':
                        depth -= 1
                    elif self.instructions[self.instruction_register] == '[':
                        depth += 1
        elif inst == ']':
            if self.tape[self.head]:
                depth = 1
                while depth:
                    self.instruction_register -= 1
                    if self.instructions[self.instruction_register] == ']':
                        depth += 1
                    elif self.instructions[self.instruction_register] == '[':
                        depth -= 1
        self.instruction_register += 1
        self.step_count += 1


    def simulate(self, max_steps: int, verbose: bool = False):
        while not self.halt and self.step_count < max_steps:
            self.step()
            if verbose:
                print(self)

    def log_state(self):
        pass

if __name__ == '__main__':
    import time
    test_machine = BoolfMachine('*[*>*[<<]*>>>*>[>]<]')
    print(test_machine)
    start = time.time()
    test_machine.simulate(max_steps=100000000)
    print(time.time() - start)
    print(test_machine)
    print(test_machine.step_count)