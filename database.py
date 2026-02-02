import os

import enemies.slime as slime
import enemies.bird as bird
import enemies.ghost as ghost
import enemies.moai as moai
import enemies.monkey as monkey

from dataclasses import dataclass

rounds = []
enemies = []
highscores = []

@dataclass
class Round:
    max_enemies: int
    enemies_until_next_round: int

@dataclass
class Enemy:
    name: str

def into_enemy_id(enemy):
    match enemy.name:
        case "Slime": return 1
        case "Bird": return 2
        case "Ghost": return 3
        case "Moai": return 4
        case "Monkey": return 5

@dataclass
class Score:
    username: str
    score: int
    time: int

def start_tables():
    start_rounds_table()
    start_enemies_table()
    start_highscores_table()


def start_rounds_table():
    global rounds
    rounds = [
        Round(7, 12),
        Round(9, 18),
        Round(11, 24),
        Round(12, 30),
        Round(14, 36),
        Round(15, 44),
        Round(17, 50),
        Round(20, 60),
        Round(21, 70),
        Round(26, 99999)
    ]

def start_enemies_table():
    global enemies
    enemies = [
        Enemy("Slime"),
        Enemy("Slime"),
        Enemy("Slime"),
        Enemy("Slime"),

        Enemy("Bird"),
        Enemy("Slime"),
        Enemy("Bird"),

        Enemy("Moai"),
        Enemy("Slime"),

        Enemy("Ghost"),
        Enemy("Moai"),

        Enemy("Monkey"),

        Enemy("Ghost"),
        Enemy("Slime"),

        Enemy("Monkey"),

        Enemy("Ghost"),
        Enemy("Bird"),

        Enemy("Bird"),
        Enemy("Slime"),
        Enemy("Moai"),

        Enemy("Slime"),
        Enemy("Bird"),
        Enemy("Moai"),
        Enemy("Ghost"),
        Enemy("Monkey")
    ]

    enemies = list(map(into_enemy_id, enemies))


def get_round_data(round_num):
    round = rounds[round_num-1]

    return {
        "max_enemies": round.max_enemies,
        "enemies_until_next_round": round.enemies_until_next_round
    }


def get_enemy(enemy_num):
    result = enemies[enemy_num]

    match result:
        case 1: return slime.Enemy()
        case 2: return bird.Enemy()
        case 3: return ghost.Enemy()
        case 4: return moai.Enemy()
        case 5: return monkey.Enemy()


def start_highscores_table():
    global highscores
    highscores = []


def save_score(username, score, time):
    global highscores
    highscores.append(Score(username, score, time))


def get_highscores():
    return list(reversed(sorted(highscores, key=lambda x: (x.score, -x.time))))
