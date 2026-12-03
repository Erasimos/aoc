import os
import sys
from pathlib import Path
script_dir = os.path.dirname(os.path.abspath(__file__))  # Current script's directory
parent_dir = os.path.abspath(os.path.join(script_dir, '..'))  # Parent directory
sys.path.insert(0, parent_dir)

from ut.common import Vec2D, Vec2DMap, read_file, print_answer

day_name = Path(__file__).stem
day_nr = day_name[4:]
puzzle_input_path = Path(__file__).parent / 'input' / f'{day_name}.txt'

def get_input():
    puzzle_input = read_file(puzzle_input_path)
    forest_map = {}
    for y, line in enumerate(puzzle_input):
        for x, el in enumerate(line):
            if el == '#':
                forest_map[Vec2D(x, y)] = el 
    return Vec2DMap(forest_map)

def count_squares(forest_map: Vec2DMap):

    square_count = 0

    for pos in forest_map.dict_map.keys():
        for x in range(pos.x + 1, forest_map.max_x + 1):

            if forest_map.dict_map.get(Vec2D(x, pos.y), '.') == '#':

                square_size = x - pos.x
                bottom_left = Vec2D(pos.x, pos.y + square_size)
                bottom_right = Vec2D(pos.x + square_size, pos.y + square_size)
 
                if forest_map.dict_map.get(bottom_left, '.') == '#' and forest_map.dict_map.get(bottom_right, '.') == '#':
                    square_count += 1

    return square_count

def count_squares_2(forest_map: Vec2DMap):

    square_count = 0
    forest_positions = list(forest_map.dict_map.keys())

    found_squares = []

    for index, forest_pos in enumerate(forest_positions):
        for other_forest_pos in forest_positions[index + 1:]:

            dx = forest_pos.x - other_forest_pos.x
            dy = forest_pos.y - other_forest_pos.y

            # mirror 1
            p1 = Vec2D(forest_pos.x - dy, forest_pos.y + dx)
            p2 = Vec2D(other_forest_pos.x - dy, other_forest_pos.y + dx)

            square1 = sorted([(forest_pos.x, forest_pos.y), (other_forest_pos.x, other_forest_pos.y), (p1.x, p1.y), (p2.x, p2.y)])

            if forest_map.dict_map.get(p1, '.') == '#' and forest_map.dict_map.get(p2, '.') == '#' and square1 not in found_squares:
                square_count += 1
                found_squares.append(square1)

            # mirror 2 
            p3 = Vec2D(forest_pos.x + dy, forest_pos.y - dx)
            p4 = Vec2D(other_forest_pos.x + dy, other_forest_pos.y - dx)

            square2 = sorted([(forest_pos.x, forest_pos.y), (other_forest_pos.x, other_forest_pos.y), (p3.x, p3.y), (p4.x, p4.y)])
            
            if forest_map.dict_map.get(p3, '.') == '#' and forest_map.dict_map.get(p4, '.') == '#' and square2 not in found_squares:
                square_count += 1
                found_squares.append(square2)

    return square_count


def part_one():

    forest_map = get_input()
    answer = count_squares(forest_map)

    print_answer(part=1, day=day_nr, answer=answer)


def part_two():

    forest_map = get_input()
    answer = count_squares_2(forest_map)
    
    print_answer(part=2, day=day_nr, answer=answer)

#part_one()
part_two()