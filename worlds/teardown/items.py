from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

try:
    from .lists import item_group_list, Level_Requirements
except (ImportError, ValueError):
    from lists import item_group_list, Level_Requirements


if TYPE_CHECKING:
    from .world import TeardownWorld

ITEM_NAME_TO_ID = {

#   Miscellaneous

    "Cash Bundle 20": 101,
    "Cash Bundle 50": 102,
    "Cash Bundle 100": 103,
    "Cash Bundle 250": 104,
    "Cash Bundle 500": 105,
    "Cash Bundle 750": 106,
    "Cash Bundle 1000": 107,
    "Cash Bundle 3000": 108,

    "Golden Banana": 110,

    "Extra Nothing": 112,

#   Base Game Campaign Unlocks

    "Old Building Problem Unlock": 201,
    "Lee Computers Unlock": 202,
    "Login Devices Unlock": 203,
    "Making Space Unlock": 204,
    "Classic Cars Unlock": 205,
    "The GPS Devices Unlock": 206,
    "The Car Wash Unlock": 207,
    "Heavy Lifting Unlock": 208,
    "The Tower Unlock": 209,
    "Fine Arts Unlock": 210,
    "Tool Up Unlock": 211,
    "Art Return Unlock": 212,
    "Covert Chaos Unlock": 213,
    "Insurance Fraud Unlock": 214,
    "The BlueTide Computers Unlock": 215,
    "The Speed Deal Unlock": 216,
    "A Wet Affair Unlock": 217,
    "Power Outage Unlock": 218,
    "(Base Game) Motivational Reminder Unlock": 219,
    "An Assortment Of Dishes Unlock": 220,
    "Flooding Unlock": 221,
    "The Chase Unlock": 222,
    "Roborazzi Unlock": 223,
    "The Secret Ingredients Unlock": 224,
    "The BlueTide Shortage Unlock": 225,
    "The Shipping Logs Unlock": 226,
    "The Alarm System Unlock": 227,
    "Moving The Goods Unlock": 228,
    "Havoc In Paradise Unlock": 229,
    "Elena's Revenge Unlock": 230,
    "Truckload Of Trouble Unlock": 231,
    "Ornament Ordeal Unlock": 232,
    "The Quilez Tools Unlock": 233,
    "Connecting The Dots Unlock": 234,
    "The Pawn Shop Unlock": 235,
    "The Droid Abduction Unlock": 236,
    "Malice In Woonderland Unlock": 237,
    "Handle With Care Unlock": 238,
    "Droid Dismount Unlock": 239,
    "The Final Diversion Unlock": 240,

#   Time Campers Campaign Unlocks

    "Stocking Up Unlock": 301,
    "Going Volatile Unlock": 302,
    "Hiding Traces Unlock": 303,
    "Preemptive Prohibition Unlock": 304,
    "Tumbling Around Unlock": 305,
    "Greasing the Gears Unlock": 306,
    "(Time Campers) Motivational Reminder Unlock": 407,
    "Four Stolen Hooves Unlock": 308,
    "Cho-Choosing Path Unlock": 309,


#   Base Game Tools

    "(Base Game) Sledge Hammer Unlock": 401,
    "(Base Game) Spraycan Unlock": 402,
    "(Base Game) Extinguisher Unlock": 403,

    "(Base Game) Blowtorch Unlock": 411,
    "(Base Game) Shotgun Unlock": 412,
    "(Base Game) Plank Unlock": 413,
    "(Base Game) Pipe Bomb Unlock": 414,
    "(Base Game) Gun Unlock": 415,
    "(Base Game) Bomb Unlock": 416,
    "(Base Game) Rocket Launcher Unlock": 417,
    "(Base Game) Rocket Booster Unlock": 418,
    "(Base Game) Leaf Blower Unlock": 419,
    "(Base Game) Cable Unlock": 420,
    "(Base Game) Vehicle Thruster Unlock": 421,
    "(Base Game) Nitroglycerin Unlock": 422,
    "(Base Game) Hunting Rifle Unlock": 423,
    "(Base Game) BlueTide Unlock": 424,

    "Blowtorch Fuel Upgrade": 431,

    "Shotgun Rounds Upgrade": 441,
    "Shotgun Range Upgrade": 442,
    "Shotgun Damage Upgrade": 443,

    "Plank Amount Upgrade": 451,
    "Plank Width Upgrade": 452,
    "Plank Max Length Upgrade": 453,

    "Pipe Bomb Rounds Upgrade": 461,
    "Pipe Bomb Blast Upgrade": 462,

    "Gun Rounds Upgrade": 471,
    "Gun Range Upgrade": 472,
    "Gun Damage Upgrade": 473,

    "Bomb Rounds Upgrade": 481,
    "Bomb Blast Upgrade": 482,

    "Rocket Launcher Rounds Upgrade": 491,
    "Rocket Launcher Blast Upgrade": 492,

    "Rocket Booster Rounds Upgrade": 501,
    "Rocket Booster Power Upgrade": 502,
    "Rocket Booster Time Upgrade": 503,

    "Leaf Blower Power Upgrade": 511,

    "Cable Amount Upgrade": 521,
    "Cable Stretch Upgrade": 522,

    "Vehicle Thruster Rounds Upgrade": 531,
    "Vehicle Thruster Power Upgrade": 532,

    "Nitroglycerin Rounds Upgrade": 541,
    "Nitroglycerin Blast Upgrade": 542,

    "Hunting Rifle Rounds Upgrade": 551,

    "BlueTide Bottles Upgrade": 561,
    "BlueTide Duration Upgrade": 562,

#   Time Camper Tools

    "(Time Campers) Sledge Hammer Unlock": 41,
    "(Time Campers) Spraycan Unlock": 42,
    "(Time Campers) Extinguisher Unlock": 43,
    "(Time Campers) Gunpowder Barrel Unlock": 58,

    "(Time Campers) Blow Lamp Unlock": 51,
    "(Time Campers) Shotgun Unlock": 52,
    "(Time Campers) Plank Unlock": 53,
    "(Time Campers) Rope Unlock": 60,
    "(Time Campers) Dynamite Unlock": 54,
    "(Time Campers) Dynamite Bundle Unlock": 56,
    "(Time Campers) Revolver Unlock": 55,
    "(Time Campers) TNT Unlock": 57,
    "(Time Campers) Rifle Unlock": 63,
    "(Time Campers) Horse Punch Unlock": 64,


}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Old Building Problem Unlock": ItemClassification.progression,
    "Lee Computers Unlock": ItemClassification.progression,
    "Login Devices Unlock": ItemClassification.progression,
    "Making Space Unlock": ItemClassification.progression,
    "Classic Cars Unlock": ItemClassification.progression,
    "The GPS Devices Unlock": ItemClassification.progression,
    "The Car Wash Unlock": ItemClassification.progression,
    "Heavy Lifting Unlock": ItemClassification.progression,
    "The Tower Unlock": ItemClassification.progression,
    "Fine Arts Unlock": ItemClassification.progression,
    "Tool Up Unlock": ItemClassification.progression,
    "Art Return Unlock": ItemClassification.progression,
    "Covert Chaos Unlock": ItemClassification.progression,
    "Insurance Fraud Unlock": ItemClassification.progression,
    "The BlueTide Computers Unlock": ItemClassification.progression,
    "The Speed Deal Unlock": ItemClassification.progression,
    "A Wet Affair Unlock": ItemClassification.progression,
    "Power Outage Unlock": ItemClassification.progression,
    "(Base Game) Motivational Reminder Unlock": ItemClassification.progression,
    "An Assortment Of Dishes Unlock": ItemClassification.progression,
    "Flooding Unlock": ItemClassification.progression,
    "The Chase Unlock": ItemClassification.progression,
    "Roborazzi Unlock": ItemClassification.progression,
    "The Secret Ingredients Unlock": ItemClassification.progression,
    "The BlueTide Shortage Unlock": ItemClassification.progression,
    "The Shipping Logs Unlock": ItemClassification.progression,
    "The Alarm System Unlock": ItemClassification.progression,
    "Moving The Goods Unlock": ItemClassification.progression,
    "Havoc In Paradise Unlock": ItemClassification.progression,
    "Elena's Revenge Unlock": ItemClassification.progression,
    "Truckload Of Trouble Unlock": ItemClassification.progression,
    "Ornament Ordeal Unlock": ItemClassification.progression,
    "The Quilez Tools Unlock": ItemClassification.progression,
    "Connecting The Dots Unlock": ItemClassification.progression,
    "The Pawn Shop Unlock": ItemClassification.progression,
    "The Droid Abduction Unlock": ItemClassification.progression,
    "Malice In Woonderland Unlock": ItemClassification.progression,
    "Handle With Care Unlock": ItemClassification.progression,
    "Droid Dismount Unlock": ItemClassification.progression,
    "The Final Diversion Unlock": ItemClassification.progression,

    "(Base Game) Sledge Hammer Unlock": ItemClassification.progression | ItemClassification.useful,
    "(Base Game) Spraycan Unlock": ItemClassification.useful,
    "(Base Game) Extinguisher Unlock": ItemClassification.progression | ItemClassification.useful,

    "(Base Game) Blowtorch Unlock": ItemClassification.progression,
    "(Base Game) Shotgun Unlock": ItemClassification.progression,
    "(Base Game) Plank Unlock": ItemClassification.progression,
    "(Base Game) Pipe Bomb Unlock": ItemClassification.progression,
    "(Base Game) Gun Unlock": ItemClassification.progression,
    "(Base Game) Bomb Unlock": ItemClassification.progression,
    "(Base Game) Rocket Launcher Unlock": ItemClassification.progression,
    "(Base Game) Rocket Booster Unlock": ItemClassification.progression,
    "(Base Game) Leaf Blower Unlock": ItemClassification.progression,
    "(Base Game) Cable Unlock": ItemClassification.progression,
    "(Base Game) Vehicle Thruster Unlock": ItemClassification.progression,
    "(Base Game) Nitroglycerin Unlock": ItemClassification.progression,
    "(Base Game) Hunting Rifle Unlock": ItemClassification.progression,
    "(Base Game) BlueTide Unlock": ItemClassification.progression,

    "Blowtorch Fuel Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Shotgun Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Shotgun Range Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Shotgun Damage Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Plank Amount Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Plank Width Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Plank Max Length Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Pipe Bomb Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Pipe Bomb Blast Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Gun Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Gun Range Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Gun Damage Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Bomb Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Bomb Blast Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Rocket Launcher Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Rocket Launcher Blast Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Rocket Booster Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Rocket Booster Power Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Rocket Booster Time Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Leaf Blower Power Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Cable Amount Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Cable Stretch Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Vehicle Thruster Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Vehicle Thruster Power Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Nitroglycerin Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,
    "Nitroglycerin Blast Upgrade": ItemClassification.progression| ItemClassification.useful,

    "Hunting Rifle Rounds Upgrade": ItemClassification.progression| ItemClassification.useful,

    "BlueTide Bottles Upgrade": ItemClassification.progression| ItemClassification.useful,
    "BlueTide Duration Upgrade": ItemClassification.progression| ItemClassification.useful,


    "Stocking Up Unlock": ItemClassification.progression,
    "Going Volatile Unlock": ItemClassification.progression,
    "Hiding Traces Unlock": ItemClassification.progression,
    "Preemptive Prohibition Unlock": ItemClassification.progression,
    "Tumbling Around Unlock": ItemClassification.progression,
    "Greasing the Gears Unlock": ItemClassification.progression,
    "(Time Campers) Motivational Reminder Unlock": ItemClassification.progression,
    "Four Stolen Hooves Unlock": ItemClassification.progression,
    "Cho-Choosing Path Unlock": ItemClassification.progression,

    "(Time Campers) Sledge Hammer Unlock": ItemClassification.progression | ItemClassification.useful,
    "(Time Campers) Spraycan Unlock": ItemClassification.useful,
    "(Time Campers) Extinguisher Unlock": ItemClassification.progression | ItemClassification.useful,
    "(Time Campers) Gunpowder Barrel Unlock": ItemClassification.progression,

    "(Time Campers) Blow Lamp Unlock": ItemClassification.progression,
    "(Time Campers) Shotgun Unlock": ItemClassification.progression,
    "(Time Campers) Plank Unlock": ItemClassification.progression,
    "(Time Campers) Rope Unlock": ItemClassification.progression,
    "(Time Campers) Dynamite Unlock": ItemClassification.progression,
    "(Time Campers) Dynamite Bundle Unlock": ItemClassification.progression,
    "(Time Campers) Revolver Unlock": ItemClassification.progression,
    "(Time Campers) TNT Unlock": ItemClassification.progression,
    "(Time Campers) Rifle Unlock": ItemClassification.progression,
    "(Time Campers) Horse Punch Unlock": ItemClassification.progression,

    "Cash Bundle 20": ItemClassification.filler,
    "Cash Bundle 50": ItemClassification.filler,
    "Cash Bundle 100": ItemClassification.filler,
    "Cash Bundle 250": ItemClassification.useful,
    "Cash Bundle 500": ItemClassification.useful,
    "Cash Bundle 750": ItemClassification.useful,
    "Cash Bundle 1000": ItemClassification.useful,
    "Cash Bundle 3000": ItemClassification.useful,


    "Golden Banana": ItemClassification.progression,
}


item_name_groups = item_group_list

class TeardownItem(Item):
    game = "Teardown"


def get_random_filler_item_name(world: TeardownWorld) -> str:
    return "Cash Bundle 20"

def create_item_with_correct_classification(world: TeardownWorld, name: str) -> TeardownItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    if name in item_name_groups["Cash Bundle"] and world.options.BundleTrack:
        classification = ItemClassification.progression

    return TeardownItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: TeardownWorld) -> None:
    itempool: list[Item] = [

    ]

#   Start of if's after all always created items

    if "Items Goal" in world.options.GoalSelection:
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))
        itempool.append(world.create_item("Golden Banana"))


    if "Base Campaign" in world.options.CampaignSelection:

        # This makes $21,000
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))
        itempool.append(world.create_item("Cash Bundle 50"))

        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))
        itempool.append(world.create_item("Cash Bundle 100"))

        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))
        itempool.append(world.create_item("Cash Bundle 250"))

        itempool.append(world.create_item("Cash Bundle 500"))
        itempool.append(world.create_item("Cash Bundle 500"))
        itempool.append(world.create_item("Cash Bundle 500"))
        itempool.append(world.create_item("Cash Bundle 500"))
        itempool.append(world.create_item("Cash Bundle 500"))
        itempool.append(world.create_item("Cash Bundle 500"))
        itempool.append(world.create_item("Cash Bundle 500"))
        itempool.append(world.create_item("Cash Bundle 500"))

        itempool.append(world.create_item("Cash Bundle 750"))
        itempool.append(world.create_item("Cash Bundle 750"))
        itempool.append(world.create_item("Cash Bundle 750"))
        itempool.append(world.create_item("Cash Bundle 750"))
        itempool.append(world.create_item("Cash Bundle 750"))

        itempool.append(world.create_item("Cash Bundle 1000"))
        itempool.append(world.create_item("Cash Bundle 1000"))
        itempool.append(world.create_item("Cash Bundle 1000"))

        itempool.append(world.create_item("Cash Bundle 3000"))
        itempool.append(world.create_item("Cash Bundle 3000"))



        amountlevelsbase = min(world.options.AmountLevels.value, 40)
        amounttoolsbase = min(world.options.AmountTools.value, 17)
        all_base_tools = list(item_group_list["Base Game Tools"])

        if world.options.StartingLevel:
            if not world.options.StartingTool:
                world.push_precollected(world.create_item("(Base Game) Sledge Hammer Unlock"))
                world.push_precollected(world.create_item("(Base Game) Spraycan Unlock"))
                world.push_precollected(world.create_item("(Base Game) Extinguisher Unlock"))

                default_start_tools = {
                    "(Base Game) Sledge Hammer Unlock",
                    "(Base Game) Spraycan Unlock",
                    "(Base Game) Extinguisher Unlock",
                }
                for tool in all_base_tools:
                    if tool not in default_start_tools:
                        itempool.append(world.create_item(tool))

                allowed_starting_tools = {
                    "(Base Game) Sledge Hammer Unlock",
                    "(Base Game) Extinguisher Unlock",
                }

                allowed_levels = []
                other_levels = []

                for level in item_group_list["All Base Game Levels"]:
                    if level in Level_Requirements:
                        requirements = Level_Requirements[level]

                        is_valid = True
                        for group, min_needed in requirements:
                            if isinstance(group, str):
                                if group not in allowed_starting_tools:
                                    is_valid = False
                                    break
                            else:
                                matching_tools = [t for t in group if t in allowed_starting_tools]
                                if len(matching_tools) < min_needed:
                                    is_valid = False
                                    break

                        if is_valid:
                            allowed_levels.append(level)
                        else:
                            other_levels.append(level)

                for _ in range(amountlevelsbase):
                    if allowed_levels:
                        chosen_level = world.random.choice(allowed_levels)
                        allowed_levels.remove(chosen_level)
                    else:
                        chosen_level = world.random.choice(other_levels)
                        other_levels.remove(chosen_level)

                    world.push_precollected(world.create_item(chosen_level))

                for leftover in allowed_levels + other_levels:
                    itempool.append(world.create_item(leftover))

            else:
                banned_starting_levels = {
                    "Flooding Unlock",
                    "The Quilez Tools Unlock",
                    "Malice In Woonderland Unlock",
                    "Handle With Care Unlock",
                    "Droid Dismount Unlock",
                    "The Final Diversion Unlock",
                }

                eligible_levels = []
                for level in item_group_list["All Base Game Levels"]:
                    if level in Level_Requirements and level not in banned_starting_levels:
                        requirements = Level_Requirements[level]
                        total_tools_needed = sum(min_needed for group, min_needed in requirements)

                        if total_tools_needed <= amounttoolsbase:
                            eligible_levels.append((level, requirements))

                starting_levels = []
                starting_tools = []

                for i in range(amountlevelsbase):
                    if eligible_levels:
                        chosen_level, requirements = world.random.choice(eligible_levels)
                        eligible_levels = [item for item in eligible_levels if item[0] != chosen_level]
                        starting_levels.append(chosen_level)

                        if i == 0:
                            for group, min_needed in requirements:
                                if isinstance(group, str):
                                    if group not in starting_tools:
                                        starting_tools.append(group)
                                else:
                                    tools_to_add = world.random.sample(group, min(min_needed, len(group)))
                                    for tool in tools_to_add:
                                        if tool not in starting_tools:
                                            starting_tools.append(tool)

                needed_extra_tools = amounttoolsbase - len(starting_tools)
                if needed_extra_tools > 0:
                    pool_for_extra = [t for t in all_base_tools if t not in starting_tools]
                    num_to_pick = min(needed_extra_tools, len(pool_for_extra))
                    starting_tools.extend(world.random.sample(pool_for_extra, num_to_pick))

                for level in starting_levels:
                    world.push_precollected(world.create_item(level))

                for tool in starting_tools:
                    world.push_precollected(world.create_item(tool))

                chosen_level_names = set(starting_levels)
                for level in item_group_list["All Base Game Levels"]:
                    if level not in chosen_level_names:
                        itempool.append(world.create_item(level))

                chosen_tool_names = set(starting_tools)
                for tool in all_base_tools:
                    if tool not in chosen_tool_names:
                        itempool.append(world.create_item(tool))

        else:
            if not world.options.StartingTool:
                world.push_precollected(world.create_item("(Base Game) Sledge Hammer Unlock"))
                world.push_precollected(world.create_item("(Base Game) Spraycan Unlock"))
                world.push_precollected(world.create_item("(Base Game) Extinguisher Unlock"))

                default_start_tools = {
                    "(Base Game) Sledge Hammer Unlock",
                    "(Base Game) Spraycan Unlock",
                    "(Base Game) Extinguisher Unlock",
                }
                for tool in all_base_tools:
                    if tool not in default_start_tools:
                        itempool.append(world.create_item(tool))

                world.push_precollected(world.create_item("Old Building Problem Unlock"))

                for level in item_group_list["All Base Game Levels"]:
                    if level != "Old Building Problem Unlock":
                        itempool.append(world.create_item(level))
            else:
                starting_tools = []
                num_to_pick = min(amounttoolsbase, len(all_base_tools))
                if num_to_pick > 0:
                    starting_tools = world.random.sample(all_base_tools, num_to_pick)

                for tool in starting_tools:
                    world.push_precollected(world.create_item(tool))

                chosen_tools = set(starting_tools)
                for tool in all_base_tools:
                    if tool not in chosen_tools:
                        itempool.append(world.create_item(tool))

                world.push_precollected(world.create_item("Old Building Problem Unlock"))

                for level in item_group_list["All Base Game Levels"]:
                    if level != "Old Building Problem Unlock":
                        itempool.append(world.create_item(level))


        if world.options.ToolUpgrades:
            itempool.append(world.create_item("Blowtorch Fuel Upgrade"))
            itempool.append(world.create_item("Blowtorch Fuel Upgrade"))
            itempool.append(world.create_item("Blowtorch Fuel Upgrade"))
            itempool.append(world.create_item("Blowtorch Fuel Upgrade"))

            itempool.append(world.create_item("Shotgun Rounds Upgrade"))
            itempool.append(world.create_item("Shotgun Rounds Upgrade"))
            itempool.append(world.create_item("Shotgun Rounds Upgrade"))
            itempool.append(world.create_item("Shotgun Rounds Upgrade"))
            itempool.append(world.create_item("Shotgun Rounds Upgrade"))
            itempool.append(world.create_item("Shotgun Rounds Upgrade"))
            itempool.append(world.create_item("Shotgun Rounds Upgrade"))

            itempool.append(world.create_item("Shotgun Range Upgrade"))
            itempool.append(world.create_item("Shotgun Range Upgrade"))

            itempool.append(world.create_item("Shotgun Damage Upgrade"))
            itempool.append(world.create_item("Shotgun Damage Upgrade"))

            itempool.append(world.create_item("Plank Amount Upgrade"))
            itempool.append(world.create_item("Plank Amount Upgrade"))
            itempool.append(world.create_item("Plank Amount Upgrade"))
            itempool.append(world.create_item("Plank Amount Upgrade"))
            itempool.append(world.create_item("Plank Amount Upgrade"))
            itempool.append(world.create_item("Plank Amount Upgrade"))
            itempool.append(world.create_item("Plank Amount Upgrade"))

            itempool.append(world.create_item("Plank Width Upgrade"))
            itempool.append(world.create_item("Plank Width Upgrade"))

            itempool.append(world.create_item("Plank Max Length Upgrade"))
            itempool.append(world.create_item("Plank Max Length Upgrade"))
            itempool.append(world.create_item("Plank Max Length Upgrade"))

            itempool.append(world.create_item("Pipe Bomb Rounds Upgrade"))
            itempool.append(world.create_item("Pipe Bomb Rounds Upgrade"))
            itempool.append(world.create_item("Pipe Bomb Rounds Upgrade"))
            itempool.append(world.create_item("Pipe Bomb Rounds Upgrade"))
            itempool.append(world.create_item("Pipe Bomb Rounds Upgrade"))

            itempool.append(world.create_item("Pipe Bomb Blast Upgrade"))
            itempool.append(world.create_item("Pipe Bomb Blast Upgrade"))

            itempool.append(world.create_item("Gun Rounds Upgrade"))
            itempool.append(world.create_item("Gun Rounds Upgrade"))
            itempool.append(world.create_item("Gun Rounds Upgrade"))
            itempool.append(world.create_item("Gun Rounds Upgrade"))
            itempool.append(world.create_item("Gun Rounds Upgrade"))

            itempool.append(world.create_item("Gun Range Upgrade"))
            itempool.append(world.create_item("Gun Range Upgrade"))
            itempool.append(world.create_item("Gun Range Upgrade"))

            itempool.append(world.create_item("Gun Damage Upgrade"))
            itempool.append(world.create_item("Gun Damage Upgrade"))

            itempool.append(world.create_item("Bomb Rounds Upgrade"))
            itempool.append(world.create_item("Bomb Rounds Upgrade"))
            itempool.append(world.create_item("Bomb Rounds Upgrade"))
            itempool.append(world.create_item("Bomb Rounds Upgrade"))
            itempool.append(world.create_item("Bomb Rounds Upgrade"))

            itempool.append(world.create_item("Bomb Blast Upgrade"))
            itempool.append(world.create_item("Bomb Blast Upgrade"))

            itempool.append(world.create_item("Rocket Launcher Rounds Upgrade"))
            itempool.append(world.create_item("Rocket Launcher Rounds Upgrade"))
            itempool.append(world.create_item("Rocket Launcher Rounds Upgrade"))

            itempool.append(world.create_item("Rocket Launcher Blast Upgrade"))
            itempool.append(world.create_item("Rocket Launcher Blast Upgrade"))

            itempool.append(world.create_item("Rocket Booster Rounds Upgrade"))
            itempool.append(world.create_item("Rocket Booster Rounds Upgrade"))
            itempool.append(world.create_item("Rocket Booster Rounds Upgrade"))

            itempool.append(world.create_item("Rocket Booster Power Upgrade"))
            itempool.append(world.create_item("Rocket Booster Power Upgrade"))

            itempool.append(world.create_item("Rocket Booster Time Upgrade"))
            itempool.append(world.create_item("Rocket Booster Time Upgrade"))

            itempool.append(world.create_item("Leaf Blower Power Upgrade"))
            itempool.append(world.create_item("Leaf Blower Power Upgrade"))
            itempool.append(world.create_item("Leaf Blower Power Upgrade"))

            itempool.append(world.create_item("Cable Amount Upgrade"))
            itempool.append(world.create_item("Cable Amount Upgrade"))
            itempool.append(world.create_item("Cable Amount Upgrade"))

            itempool.append(world.create_item("Cable Stretch Upgrade"))
            itempool.append(world.create_item("Cable Stretch Upgrade"))

            itempool.append(world.create_item("Vehicle Thruster Rounds Upgrade"))
            itempool.append(world.create_item("Vehicle Thruster Rounds Upgrade"))
            itempool.append(world.create_item("Vehicle Thruster Rounds Upgrade"))

            itempool.append(world.create_item("Vehicle Thruster Power Upgrade"))
            itempool.append(world.create_item("Vehicle Thruster Power Upgrade"))

            itempool.append(world.create_item("Nitroglycerin Rounds Upgrade"))
            itempool.append(world.create_item("Nitroglycerin Rounds Upgrade"))
            itempool.append(world.create_item("Nitroglycerin Rounds Upgrade"))

            itempool.append(world.create_item("Nitroglycerin Blast Upgrade"))
            itempool.append(world.create_item("Nitroglycerin Blast Upgrade"))
            itempool.append(world.create_item("Nitroglycerin Blast Upgrade"))

            itempool.append(world.create_item("Hunting Rifle Rounds Upgrade"))
            itempool.append(world.create_item("Hunting Rifle Rounds Upgrade"))

            itempool.append(world.create_item("BlueTide Bottles Upgrade"))
            itempool.append(world.create_item("BlueTide Bottles Upgrade"))

            itempool.append(world.create_item("BlueTide Duration Upgrade"))
            itempool.append(world.create_item("BlueTide Duration Upgrade"))


        if world.options.BundleTrack:
            # This makes $20,750
            itempool.append(world.create_item("Cash Bundle 500"))
            itempool.append(world.create_item("Cash Bundle 500"))
            itempool.append(world.create_item("Cash Bundle 500"))
            itempool.append(world.create_item("Cash Bundle 500"))
            itempool.append(world.create_item("Cash Bundle 500"))
            itempool.append(world.create_item("Cash Bundle 500"))

            itempool.append(world.create_item("Cash Bundle 750"))
            itempool.append(world.create_item("Cash Bundle 750"))
            itempool.append(world.create_item("Cash Bundle 750"))
            itempool.append(world.create_item("Cash Bundle 750"))
            itempool.append(world.create_item("Cash Bundle 750"))

            itempool.append(world.create_item("Cash Bundle 1000"))
            itempool.append(world.create_item("Cash Bundle 1000"))
            itempool.append(world.create_item("Cash Bundle 1000"))
            itempool.append(world.create_item("Cash Bundle 1000"))
            itempool.append(world.create_item("Cash Bundle 1000"))

            itempool.append(world.create_item("Cash Bundle 3000"))
            itempool.append(world.create_item("Cash Bundle 3000"))
            itempool.append(world.create_item("Cash Bundle 3000"))


    if "Time Campers" in world.options.CampaignSelection:
        amountlevelstime = min(world.options.AmountLevels.value, 9)
        amounttoolstime = max(1, min(world.options.AmountTools.value, 14))
        all_tc_tools = list(item_group_list["Time Campers Tools"]) if "Time Campers Tools" in item_group_list else []

        if world.options.StartingLevel:
            if not world.options.StartingTool:
                world.push_precollected(world.create_item("(Time Campers) Sledge Hammer Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Spraycan Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Extinguisher Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Blow Lamp Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Shotgun Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Plank Unlock"))

                default_tc_tools = {
                    "(Time Campers) Sledge Hammer Unlock",
                    "(Time Campers) Spraycan Unlock",
                    "(Time Campers) Extinguisher Unlock",
                    "(Time Campers) Blow Lamp Unlock",
                    "(Time Campers) Shotgun Unlock",
                    "(Time Campers) Plank Unlock",
                }
                for tool in all_tc_tools:
                    if tool not in default_tc_tools:
                        itempool.append(world.create_item(tool))

                allowed_starting_tools = {
                    "(Time Campers) Sledge Hammer Unlock",
                    "(Time Campers) Extinguisher Unlock",
                }

                sledge_only_levels = []
                other_levels = []

                for level in item_group_list["All Time Camper Levels"]:
                    if level in Level_Requirements:
                        requirements = Level_Requirements[level]

                        is_sledge_only = True
                        for group, min_needed in requirements:
                            if isinstance(group, str):
                                if group not in allowed_starting_tools:
                                    is_sledge_only = False
                                    break
                            else:
                                matching_tools = [t for t in group if t in allowed_starting_tools]
                                if len(matching_tools) < min_needed:
                                    is_sledge_only = False
                                    break

                        if is_sledge_only:
                            sledge_only_levels.append(level)
                        else:
                            other_levels.append(level)

                for _ in range(amountlevelstime):
                    if sledge_only_levels:
                        chosen_level = world.random.choice(sledge_only_levels)
                        sledge_only_levels.remove(chosen_level)
                    else:
                        chosen_level = world.random.choice(other_levels)
                        other_levels.remove(chosen_level)

                    world.push_precollected(world.create_item(chosen_level))

                for leftover in sledge_only_levels + other_levels:
                    itempool.append(world.create_item(leftover))
            else:

                eligible_levels = []
                for level in item_group_list["All Time Camper Levels"]:
                    if level in Level_Requirements:
                        requirements = Level_Requirements[level]
                        total_tools_needed = sum(min_needed for group, min_needed in requirements)

                        if total_tools_needed <= amounttoolstime:
                            eligible_levels.append((level, requirements))

                starting_levels = []
                starting_tools = []

                for i in range(amountlevelstime):
                    if eligible_levels:
                        chosen_level, requirements = world.random.choice(eligible_levels)
                        eligible_levels = [item for item in eligible_levels if item[0] != chosen_level]
                        starting_levels.append(chosen_level)
                        print(f"Final Score {chosen_level}{starting_levels}")

                        # Extract individual tools needed only for the first level
                        if i == 0:
                            for group, min_needed in requirements:
                                if isinstance(group, str):
                                    if group not in starting_tools:
                                        starting_tools.append(group)
                                else:
                                    tools_to_add = world.random.sample(group, min(min_needed, len(group)))
                                    for tool in tools_to_add:
                                        if tool not in starting_tools:
                                            starting_tools.append(tool)

                # Gather fallback Time Camper tools if all_tc_tools is empty
                if not all_tc_tools:
                    tool_group_keys = [
                        "(Time Campers) Destruction Tools",
                        "(Time Campers) Heavy Destruction Tools",
                        "(Time Campers) Gun Tools",
                    ]
                    for key in tool_group_keys:
                        if key in item_group_list:
                            for tool in item_group_list[key]:
                                if tool not in all_tc_tools:
                                    all_tc_tools.append(tool)
                    single_tc_tools = [
                        "(Time Campers) Plank Unlock",
                        "(Time Campers) Rope Unlock",
                        "(Time Campers) Gunpowder Barrel Unlock",
                    ]
                    for tool in single_tc_tools:
                        if tool not in all_tc_tools:
                            all_tc_tools.append(tool)

                # Fill remaining starting tool slots up to amounttoolstime (outside the level loop!)
                needed_extra_tools = amounttoolstime - len(starting_tools)
                if needed_extra_tools > 0:
                    pool_for_extra = [t for t in all_tc_tools if t not in starting_tools]
                    num_to_pick = min(needed_extra_tools, len(pool_for_extra))
                    starting_tools.extend(world.random.sample(pool_for_extra, num_to_pick))

                # Push all precollected starting levels and tools
                for level in starting_levels:
                    world.push_precollected(world.create_item(level))

                for tool in starting_tools:
                    world.push_precollected(world.create_item(tool))

                # Append all remaining unchosen levels and tools to the itempool
                chosen_level_names = set(starting_levels)
                for level in item_group_list["All Time Camper Levels"]:
                    if level not in chosen_level_names:
                        itempool.append(world.create_item(level))

                chosen_tool_names = set(starting_tools)
                for tool in all_tc_tools:
                    if tool not in chosen_tool_names:
                        itempool.append(world.create_item(tool))

        else:
            if world.options.StartingTool:
                amount_tools = max(2, min(world.options.AmountTools.value, 14))

                starting_tools = ["(Time Campers) Plank Unlock"]
                heavy_tools = list(item_group_list["(Time Campers) Heavy Destruction Tools"])
                if heavy_tools:
                    starting_tools.append(world.random.choice(heavy_tools))

                remaining_pool = [
                    tool for tool in item_group_list["All Time Camper Tools"]
                    if tool not in starting_tools
                ]

                needed_extra = amount_tools - len(starting_tools)
                if needed_extra > 0 and remaining_pool:
                    starting_tools.extend(world.random.sample(remaining_pool, min(needed_extra, len(remaining_pool))))

                for tool in item_group_list["All Time Camper Tools"]:
                    if tool in starting_tools:
                        world.push_precollected(world.create_item(tool))
                    else:
                        itempool.append(world.create_item(tool))

                world.push_precollected(world.create_item("Stocking Up Unlock"))

                for level in item_group_list["All Time Camper Levels"]:
                    if level != "Stocking Up Unlock":
                        itempool.append(world.create_item(level))

            else:
                world.push_precollected(world.create_item("(Time Campers) Sledge Hammer Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Spraycan Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Extinguisher Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Blow Lamp Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Shotgun Unlock"))
                world.push_precollected(world.create_item("(Time Campers) Plank Unlock"))

                default_tc_tools_unrandomized = {
                    "(Time Campers) Sledge Hammer Unlock",
                    "(Time Campers) Spraycan Unlock",
                    "(Time Campers) Extinguisher Unlock",
                    "(Time Campers) Blow Lamp Unlock",
                    "(Time Campers) Shotgun Unlock",
                    "(Time Campers) Plank Unlock",
                }
                for tool in all_tc_tools:
                    if tool not in default_tc_tools_unrandomized:
                        itempool.append(world.create_item(tool))

                world.push_precollected(world.create_item("Stocking Up Unlock"))

                for level in item_group_list["All Time Camper Levels"]:
                    if level != "Stocking Up Unlock":
                        itempool.append(world.create_item(level))




    # The length of our itempool is easy to determine, since we have it as a list.
    number_of_items = len(itempool)

    # What we actually want is the number of *unfilled* locations. Luckily, there is a helper method for this:
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))

    # Now, we just subtract the number of items from the number of locations to get the number of empty item slots.
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    # You can just use this function directly to create as many filler items as you need to complete your itempool.
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    # This is how the generator actually knows about the existence of our items.
    world.multiworld.itempool += itempool