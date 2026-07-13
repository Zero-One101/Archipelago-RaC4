from typing import TYPE_CHECKING

from BaseClasses import Location, Region
from worlds.rac4.constants.options import OptionConstants

if TYPE_CHECKING:
    from worlds.rac4.world import RaC4World

class GameLocation(Location):
    """RaC4 Game Location"""
    game = OptionConstants.GAME_TITLE