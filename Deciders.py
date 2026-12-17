from TuringMachine import TuringMachine

def decide_cycler(machine_def:str, simulate_depth:int):
    machine = TuringMachine(machine_def)
    states_checked:set = {str(machine)}
    while machine.step_count < simulate_depth:
        machine.step()
        if str(machine) in states_checked:
            return True, machine.step_count
        if machine.halt:
            return False
        states_checked.add(str(machine))
    return False



if __name__ == "__main__":
    machine_def:str = "1RB0LE_1LC1LA_1LD1LB_1RB---_0RE1RB"
    simulate_depth:int = 1000
    print(decide_cycler(machine_def, simulate_depth))