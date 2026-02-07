from __future__ import annotations

import json
from enum import Enum

################################################################################
class State:
    ''' A class to implement a State object for use in the Turing machine.
        Notes:
          - __eq__ is implemented to allow comparing State objects by name
                rather than id / memory address
          - __hash__ is implemented to allow State objects to be hased
                (e.g., for use as a dictionary key)
          - From  
            https://docs.python.org/3/reference/datamodel.html#object.__hash__:
            "If a class ... defines __eq__() but not __hash__(), its instances
            will not be usable as items in hashable collections.

            If a class defines mutable objects and implements an __eq__()
            method, it should not implement __hash__(), since the
            implementation of hashable collections requires that a key’s hash
            value is immutable (if the object’s hash value changes, it will be
            in the wrong hash bucket)."
          - Hence, the State class is made immutable as follows:
            - instance variable _name is made "private" 
            - bypass State's __setattr__ (using object's) in __init__
            - @property-decorated name function returns the value of _name
            - __setattr__ always raises an AttributeError if ever an attempt
                to change the contents of a State object
    '''
    __slots__ = ('_name')

    def __init__(self, name: str) -> None: 
        # bypass State's __setattr__ during init, using object's instead,
        # for implemeting immutable State
        object.__setattr__(self, '_name', name)

    # implement both __str__ and __repr__ so that printing an individual
    # State and printing some container (e.g., tuple, list) of States
    # will "do the right thing" in appearance
    def __str__(self)  -> str: return self.name
    def __repr__(self) -> str: return str(self)

    # see docstring above RE making State objects immutable
    @property
    def name(self) -> str:
        return self._name

    def __setattr__(self, name: str, value: str) -> None:
        raise AttributeError(f"Cannot modify immutable State object")

    # see docstring above RE implementing __eq__ and __hash__
    def __eq__(self, other: State) -> bool:  
        if not isinstance(other, State):
            # see: https://docs.python.org/3/library/constants.html#NotImplemented
            return NotImplemented
        return self.name == other.name

    def __hash__(self) -> int:
        return hash(self.name)

################################################################################
class Direction(Enum):
    ''' a simple enumeration to implement the movement direction for
        the Turing machine head '''
    R = 0
    L = 1

    # implement both __str__ and __repr__ so that printing an individual
    # direction and printing some container (e.g., tuple, list) of directions
    # will "do the right thing" in appearance
    def __str__(self)  -> str: return {self.R:"RIGHT", self.L:"LEFT"}[self]
    def __repr__(self) -> str: return str(self)

################################################################################
class TuringMachine:
    __slots__ = ('name', 'desc', 'states', 'sigma', 'gamma', 'delta', 
                 'start', 'accept', 'reject', 'blank', 
                 'tape', 'head_pos', 'current_state')
    
    def __init__(self, filename: str) -> None:
        # open json data
        with open(filename, "r") as f:
            data = json.load(f)
        
        self.name = data["name"]
        self.desc = data["desc"]
        
        # dict name: StateObj
        # we can use same objects for start, accept, etc
        self.states = {name: State(name) for name in data["states"]}

        # assign start, accept, reject with dict
        try:
            self.start = self.states[data["start"]]
            self.accept = self.states[data["accept"]]
            self.reject = self.states[data["reject"]]
        except KeyError as err:
            raise ValueError(f"state not defined in list: {err}")
        
        self.sigma = data["sigma"]
        self.gamma = data["gamma"]
        self.blank = data["blank"]

        # process delta [transitions]
        # map (state, character) - > (state, character, direction)
        self.delta = {}
        for d in data["delta"]:
            current_state_name = d["state"]
            read_sym = d["read"]
            next_state_name = d["next"]
            write_sym = d["write"]
            move_dir_str = d["move"]

            # sanity checks
            if current_state_name not in self.states:
                raise ValueError(f"transition state {current_state_name} unknown")
            if next_state_name not in self.states:
                raise ValueError(f"transition next state {next_state_name} unknown")
            if read_sym not in self.gamma:
                raise ValueError(f"read symbol '{read_sym}' not in gamma")
            if write_sym not in self.gamma:
                raise ValueError(f"write symbol '{write_sym}' not in gamma")
            
            # store in dict
            key = (self.states[current_state_name], read_sym)
            val = (self.states[next_state_name], write_sym, Direction[move_dir_str])
            self.delta[key] = val
        
        # sanity check for blanks
        if self.blank in self.sigma:
            raise ValueError("blank symbol cannot be in input alphabet (sigma)")
        if self.blank not in self.gamma:
            raise ValueError("blank symbol must be in tape alphabet (gamma)")
        
        # initialize simulation variables 
        self.tape = []
        self.head_pos = 0
        self.current_state = self.start

    def printCurrentState(self) -> None:
        # format:
        # state: q0
        # tape: 01010101__
        #       ^
        tape_str = "".join(self.tape)
        print(f"state: {self.current_state.name}")
        print(f"tape: {tape_str}")
        print(f"  {" " * self.head_pos}")

    def process(self, input_str: str, debug: bool = False) -> tuple[bool, str]:
        # reset machine
        self.current_state = self.start
        self.head_pos = 0

        # initialize tape
        self.tape = list(input_str) + [self.blank, self.blank]

        # simulation loop
        while self.current_state != self.accept and self.current_state != self.reject:
            if debug:
                self.printCurrentState()
            if self.head_pos >= len(self.tape):
                self.tape.append(self.blank)
            read_sym = self.tape[self.head_pos]

            # loopup transitions
            if (self.current_state, read_sym) not in self.delta:
                # implicit reject if no transition def
                self.current_state = self.reject
                break

            next_state, write_sym, direction = self.delta[(self.current_state, read_sym)]

            # write symbol
            self.tape[self.head_pos] = write_sym

            # transition state
            self.current_state = next_state

            # move head
            if direction == Direction.R:
                self.head_pos += 1
            elif direction == Direction.L:
                if self.head_pos > 0:
                    self.head_pos -= 1
                # if head_pos is 0, stay put
        if debug:
            self.printCurrentState()
        # return: accepted, final tape string with no blanks 
        final_tape = "".join(self.tape).replace(self.blank, "")
        return (self.current_state == self.accept, final_tape)

    def __str__(self) -> str:
        result  = "Q:      {" + ','.join(s for s in self.states) + "}\n"
        result += "Σ:      {" + ','.join(symbol for symbol in self.sigma) + "}\n"
        result += "Γ:      {" + ','.join(symbol for symbol in self.gamma) + "}\n"
        result += f"start:  {self.start}\n"
        result += f"accept: {self.accept}\n"
        result += f"reject: {self.reject}\n"
        result += f"δ:      {self.delta}"
        return result

# helper functions
def main_right_shift ():
    tm = TuringMachine("tm_right_shift.json")
    print("\ntesting right shift")
    test_inputs = ["1011", "00", "1", ""]
    for s in test_inputs:
        res = tm.process(s)
        print(f"input: '{s}' -> output: '{res[1]}' (accepted: {res[0]})")

def main_left_shift():
    tm = TuringMachine("tm_left_shift.json")
    print("\ntesting left shift")
    test_inputs = ["x1011", "x0", "101", "x"]
    for s in test_inputs:
        res = tm.process(s)
        print(f"input: '{s}' -> output: '{res[1]}' (accepted: {res[0]})")

def main_add_one():
    tm = TuringMachine("tm_add_one.json")
    print("\ntesting add one")
    test_inputs = ["x101", "x1111", "x0", "x"]
    for s in test_inputs:
        res = tm.process(s)
        print(f"input: '{s}' -> output: '{res[1]}' (accepted: {res[0]})")

def main_binary_increment():
    print("\ntesting full binary increment")
    tm_r = TuringMachine("tm_right_shift.json")
    tm_add = TuringMachine("tm_add_one.json")
    tm_l = TuringMachine("tm_left_shift.json")
    
    test_inputs = ["101", "111", "0", "1011"]
    for s in test_inputs:
        # right shift
        _, out1 = tm_r.process(s)
        # add one
        _, out2 = tm_add.process(out1)
        # left shift
        _, out3 = tm_l.process(out2)
        print(f"original: {s} -> incremented: {out3}")

def main_anbncn():
    tm = TuringMachine("tm_aNbNcN.json")
    print("\ntesting a^n b^n c^n")
    test_inputs = ["abc", "aabbcc", "aaabbbccc", "aabbc", "abcc", "ac", "bac"]
    for s in test_inputs:
        res = tm.process(s)
        print(f"input: '{s}' -> accepted: {res[0]}")

################################################################################
def main_examples() -> None:
    # demonstrate that two different State objects have same name are equal
    q0     = State("q0")
    q0_new = State("q0")
    print(f"q0 == q0_new? {q0 == q0_new} [True]")
    print(f"name of state q0:     {q0.name}")
    print(f"name of state q0_new: {q0_new.name}\n")

    # demonstrate that State objects are immutable
    try:
        q0._name = "queue0"
    except Exception as error:
        print(f"Demonstrating that State objects are immutable:")
        print(f"\t{error}\n")

    # demonstrate that State objects are hashable
    container = {q0:"x"}
    print(f"container       = {container}")
    print(f"type(container) = {type(container)}")
    print(f"container[q0]   = {repr(container[q0])}\n")

    # set a direction directly
    left = Direction.L
    print(f"type of left: {type(left)}")
    print(f"left:         {str(left)}")

    # set a direction using string lookup (as will appear in JSON)
    move = "R"
    right = Direction[move]
    print(f"type of right: {type(right)}")
    print(f"right:         {str(right)}")

    main_right_shift()
    main_left_shift()
    main_add_one()
    main_binary_increment()
    main_anbncn()

if __name__ == "__main__":
    main_examples()
