# Justfile for Advent of Code 2025

run day part input:
    python {{day}}/aoc2025{{day}}{{part}}.py < {{day}}/inputs/{{input}}.txt

example day part:
    just run {{day}} {{part}} example

puzzle day part:
    just run {{day}} {{part}} puzzle
