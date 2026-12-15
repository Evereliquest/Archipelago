from dataclasses import dataclass

from Options import PerGameCommonOptions, Range, Toggle, DefaultOnToggle, Choice

class GrowlabAmount(Range):
    """
    Amount of Grow Labs required to goal
    """
    display_name = "Grow Lab Amount"

    range_start = 1
    range_end = 7
    default = 3


class GrowlabExtra(Toggle):
    """
    Randomizes the blocks gained from optional chests in each Grow Lab, and creates a locaiton there instead
    """
    display_name = "Grow Lab Optional Chests"


class RandomizePlantUnlocks(DefaultOnToggle):
    """
    Makes items for each plant unlock and locations for harvesting said plants
    """
    display_name = "Randomize Plant Unlocks"


class MainQuestSanity(Choice):
   """
   Randomizes all Main Quests

   Vanilla keeps items as rewards for the quests, as Vanilla does
   Randomize randomizes the items but does not create locations (No Reward for Completing Quest)
   Full randomizes items and creates a location as a reward
   """
   display_name = "Main Quest Sanity"

   option_vanilla = 0
   option_randomize = 1
   option_full = 2

   default = option_full


class SupplyQuestSanity(Choice):
   """
   Randomizes all Farmer Supply Quests

   Vanilla keeps items as rewards for the quests, as Vanilla does
   Randomize randomizes the items but does not create locations (No Reward for Completing Quest)
   Full randomizes items and creates a location as a reward
   """
   display_name = "Supply Quest Sanity"

   option_vanilla = 0
   option_randomize = 1
   option_full = 2

   default = option_full


class SideQuestSanity(Toggle):
   """
   Randomizes all Building Side Quests
   """
   display_name = "Side Quest Sanity"


class FarmerQuestSanity(Toggle):
   """
   Randomizes all Farmer Build Quests
   """
   display_name = "Farmer Quest Sanity"


class ScrapperQuestSanity(Toggle):
   """
   Randomizes all Scrapper Build Quests
   """
   display_name = "Scrapper Quest Sanity"


class BuildBotSanity(Toggle):
   """
   Randomizes the Craftbot and similar bots (Including resource collector)
   """
   display_name = "Build Bot Sanity"


class Schembot(Toggle):
   """
   Makes the Schematic bot an item (reduces sphere 1)
   """
   display_name = "Randomize Schematic Bot"


class BadBotSanity(Toggle):
   """
   Makes locations for killing each hostile bot type
   """
   display_name = "Hostile Bot Sanity"


class TraderSanity(Choice):
   """
   Adds Locations for depositing to the trader

   Vanilla keeps items as rewards for the quests, as Vanilla does
   Randomize randomizes the items but does not create locations (No Reward for Completing Quest)
   Full randomizes items and creates a location as a reward
   """
   display_name = "Trader Sanity"

   option_vanilla = 0
   option_randomize = 1
   option_full = 2

   default = option_full


class MineSanity(Choice):
   """
   Randomizes parts of the Mining Hub

   Vanilla leaves items alone, so regular gameplay in the Mining Hub
   Randomize randomizes items like Keycards and Schematics from the Vault Trader, but doesn't create locations
   Full randomizes items and creates a locations in the Mining Hub.
   """
   display_name = "Mining Hub Sanity"

   option_vanilla = 0
   option_randomize = 1
   option_full = 2

   default = option_full


class GarmentSanity(Range):
    """
    Amount of Garment locations to add to the Dress Bot
    """
    display_name = "Garment Sanity"

    range_start = 0
    range_end = 30
    default = 0


class SpudGunSanity(Toggle):
   """
   Randomizes Spud Guns
   Note, Does not create any locations to replace quests that usually provide spudguns
   """
   display_name = "Spud Gun Sanity"


#Not Doing logic for this yet
class KeySanity(Toggle):
   """
   Randomizes your Hammer, Lift, and Log Book
   !!!
   Logic Not Implemented with this in mind yet. Coming Soon
   !!!
   """
   display_name = "Key Items Sanity"


class InitialSchematics(Toggle):
   """
   Randomizes Initial Schematics in Craftbot (excluding Mini Craftbot recipes)
   Makes Locations for crafting each of them
   """
   display_name = "Randomize Initial Schematics"


class SchematicBoxes(Toggle):
   """
   Randomizes the Schematics found in Schematic Boxes
   Makes Locations for crafting each of them
   """
   display_name = "Schematic Box Sanity"


 # Cook bot sanity
 # Trader depositing sanity in a range
 # Schematic Samples


@dataclass
class ScrapMechanicOptions(PerGameCommonOptions):
    GrowlabAmount: GrowlabAmount
    GrowlabExtra: GrowlabExtra
    RandomizePlantUnlocks: RandomizePlantUnlocks
    InitialSchematics: InitialSchematics
    SchematicBoxes: SchematicBoxes
    MainQuestSanity: MainQuestSanity
    SupplyQuestSanity: SupplyQuestSanity
    SideQuestSanity: SideQuestSanity
    FarmerQuestSanity: FarmerQuestSanity
    ScrapperQuestSanity: ScrapperQuestSanity
    BuildBotSanity: BuildBotSanity
    Schembot: Schembot
    BadBotSanity: BadBotSanity
    TraderSanity: TraderSanity
    MineSanity: MineSanity
    GarmentSanity: GarmentSanity
    SpudGunSanity: SpudGunSanity
    KeySanity: KeySanity

