import os
import sys
from pathlib import Path
script_dir = os.path.dirname(os.path.abspath(__file__))  # Current script's directory
parent_dir = os.path.abspath(os.path.join(script_dir, '..'))  # Parent directory
sys.path.insert(0, parent_dir)

from ut.common import Vec2D, read_file_raw, print_answer

day_name = Path(__file__).stem
day_nr = day_name[4:]
puzzle_input_path = Path(__file__).parent / 'input' / f'{day_name}.txt'

def get_input():
    puzzle_input = read_file_raw(puzzle_input_path)
    return puzzle_input

WAYPOINT_DISTS = {
    'r': {
        'r': 6,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    },
    'o': {
        'r': 5,
        'o': 6,
        'y': 1,
        'g': 2,
        'b': 3,
        'v': 4
    },
    'y': {
        'r': 4,
        'o': 5,
        'y': 6,
        'g': 1,
        'b': 2,
        'v': 3
    },
    'g': {
        'r': 3,
        'o': 4,
        'y': 5,
        'g': 6,
        'b': 1,
        'v': 2
    },
    'b': {
        'r': 2,
        'o': 3,
        'y': 4,
        'g': 5,
        'b': 6,
        'v': 1
    },
    'v': {
        'r': 1,
        'o': 2,
        'y': 3,
        'g': 4,
        'b': 5,
        'v': 6
    },
}    

def rearrange_program(program):
    current_program = list(program)
    current_waypoint = 'r'
    rearranged_program = []

    while current_program:

        longest_step = 0
        next_waypoint = None

        for instruction in current_program:
            step = WAYPOINT_DISTS[current_waypoint][instruction]
            if step > longest_step:
                longest_step = step
                next_waypoint = instruction

        current_waypoint = next_waypoint
        current_program.remove(current_waypoint)
        rearranged_program.append(current_waypoint)

    return rearranged_program


class Robot:
    def __init__(self):
        self.current_waypoint = 'r'
        self.traveled_distance = 0

    def go_to(self, waypoint: str):

        self.traveled_distance += WAYPOINT_DISTS[self.current_waypoint][waypoint]
        self.current_waypoint = waypoint

def part_one():

    robot_instructions = get_input()

    robot = Robot()

    for robot_instruction in robot_instructions:
        robot.go_to(robot_instruction)

    answer = robot.traveled_distance

    print_answer(part=1, day=day_nr, answer=answer)


def part_two():

    robot_instructions = get_input()
    robot_instructions = rearrange_program(robot_instructions)
    
    robot = Robot()
    
    for robot_instruction in robot_instructions:
        robot.go_to(robot_instruction)

    answer = robot.traveled_distance

    print_answer(part=2, day=day_nr, answer=answer)

part_one()
part_two()