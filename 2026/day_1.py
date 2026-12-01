import os
import sys
from pathlib import Path
script_dir = os.path.dirname(os.path.abspath(__file__))  # Current script's directory
parent_dir = os.path.abspath(os.path.join(script_dir, '..'))  # Parent directory
sys.path.insert(0, parent_dir)

from ut.common import Vec2D, read_file, print_answer

day_name = Path(__file__).stem
day_nr = day_name[4:]
puzzle_input_path = Path(__file__).parent / 'input' / f'{day_name}.txt'

def get_input():
    puzzle_input = read_file(puzzle_input_path)
    id_list = [int(el) for el in puzzle_input]
    return id_list

def get_three_most_common(id_list):
    id_counts = {}
    for id in id_list:
        id_counts[id] = id_counts.get(id, 0) + 1


    sorted_ids = {k: v for k, v in sorted(id_counts.items(), key=lambda item: item[1])}
    return list(sorted_ids.keys())[-3:]

def get_three_least_common(id_list):
    id_counts = {}
    for id in id_list:
        id_counts[id] = id_counts.get(id, 0) + 1


    sorted_ids = {k: v for k, v in sorted(id_counts.items(), key=lambda item: item[1])}
    return list(sorted_ids.keys())[0:3]

def part_one():

    id_list = get_input()
    three_most_common_ids = get_three_most_common(id_list=id_list)
    
    answer = three_most_common_ids[0] * three_most_common_ids[1] * three_most_common_ids[2]

    print_answer(part=1, day=day_nr, answer=answer)


def part_two():

    id_list = get_input()
    three_least_common_ids = get_three_least_common(id_list=id_list)
        
    answer = three_least_common_ids[0] * three_least_common_ids[1] * three_least_common_ids[2]
    
    print_answer(part=1, day=day_nr, answer=answer)

part_one()
part_two()