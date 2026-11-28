class Bestiary:
    def __init__(self):
        self.monster: dict[int, Monster]
    def add_monster(self, monster:Monster):
        self.monster[monster.number] = monster
    def get_monster(self, number:int):
        if number not in self.Monster:
            raise KeyError(f"Enemy #{number} was not found.")
        return self.monster[number]
class Monster:
    def __init__(self, name:str, number:int ,drop: list[item_drop]):
        self.monster_name = name
        self.number = number
        self.drop = drop
    def get_item_drop(self, hero : Hero_level):
        available_drop = []
        for drop in self.drop:
            if drop.is_avaliable_for(hero.level):
                available_drop.append(drop)
            return available_drop

class item_drop:
    def __init__(self,require_level : int, item_name = str):
        self.require_level = require_level
        self.item_name = item_name

    def is_avaliable_for(self, hero_level:int):
        if self.require_level is None:
            return True
        return hero_level >= self.require_level

    def get_display(self):
        if self.require_level is None:
            return f"- {self.item_name} (always available)"
        return f"- {self.item_name} (level {self.required_level})"

class Hero_level:
    def __init__(self, level:int):
        if level < 1 :
            print("level at least 1")
        self.level = level
