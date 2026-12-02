"""Forage through the first down staircase before a prayer-fed grind starts fainting."""
from .character import Character
from .glyph import G, Hunger
from .level import Level
from .strategy import Strategy
from . import utils


class FoodTrip:
    def __init__(self, dive):
        self.dive = dive
        self.agent = dive.agent
        self.until = 0
        self.tried = False

    @Strategy.wrap
    def forage(self):
        a = self.agent
        bl = a.blstats
        if self.dive.diving or a.character.role != Character.CAVEMAN or bl.hunger_state != Hunger.HUNGRY:
            yield False
        level = a.current_level()
        if level.dungeon_number != Level.DUNGEONS_OF_DOOM or level.level_number not in (1, 2):
            yield False
        if (a.character.prop.blind or a.character.prop.hallu or a.character.prop.stun
                or a.character.prop.confusion or bl.hitpoints * 4 < bl.max_hitpoints * 3
                or a.edible_carried_food() or self.dive.edible_corpse_within(8)):
            yield False
        if level.level_number == 1:
            # Reserve the initial prayer. Try the second floor only once, while
            # it still has unexplored rooms and the character has time to walk.
            if (self.tried or a.last_prayer_turn is None or (Level.DUNGEONS_OF_DOOM, 2) in a.levels
                    or a.is_safe_to_pray(a.SAFE_HUNGER_PRAYER_GAP)):
                yield False
            stairs = list(zip(*utils.isin(level.objects, G.STAIR_DOWN).nonzero()))
            if not stairs or a.get_visible_monsters():
                yield False
            dis = a.bfs()
            near = [p for p in stairs if 0 <= dis[p] <= 35]
            if not near:
                yield False
            yield True
            pos = (bl.y, bl.x)
            if pos in near:
                self.tried = True
                self.until = bl.time + 140
                a.move('>')
            else:
                a.go_to(*min(near, key=lambda p: dis[p]))
            return
        if not self.tried or bl.time >= self.until or a.get_visible_monsters():
            yield False
        # Replan near every new pile. The normal heal/eat/fight hooks have
        # higher priority and decide what to consume if food becomes available.
        yield True
        if a.inventory.pickup_and_drop_items().run(return_condition=True):
            return
        start = a.step_count
        if not self.dive.exploration(0).until(a, lambda: a.step_count >= start + 8).run(return_condition=True):
            self.until = 0
            a.search()
