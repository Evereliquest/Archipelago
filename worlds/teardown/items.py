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
    rolled_tools = set()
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


        if world.options.StartingTool:
            amount = world.options.AmountTools.value
            startingtools = list(item_name_groups["Base Game Tools"])

            for number in range(amount):
                chosentool = world.random.choice(startingtools)

                startingtools.remove(chosentool)

                world.push_precollected(world.create_item(chosentool))
                rolled_tools.add(chosentool)

            for leftover in startingtools:
                itempool.append(world.create_item(leftover))


        else:
            world.push_precollected(world.create_item("(Base Game) Sledge Hammer Unlock"))
            world.push_precollected(world.create_item("(Base Game) Spraycan Unlock"))
            world.push_precollected(world.create_item("(Base Game) Extinguisher Unlock"))

            rolled_tools.update([
                "(Base Game) Sledge Hammer Unlock",
                "(Base Game) Spraycan Unlock",
                "(Base Game) Extinguisher Unlock"
            ])

            itempool.append(world.create_item("(Base Game) Blowtorch Unlock"))
            itempool.append(world.create_item("(Base Game) Shotgun Unlock"))
            itempool.append(world.create_item("(Base Game) Plank Unlock"))
            itempool.append(world.create_item("(Base Game) Pipe Bomb Unlock"))
            itempool.append(world.create_item("(Base Game) Gun Unlock"))
            itempool.append(world.create_item("(Base Game) Bomb Unlock"))
            itempool.append(world.create_item("(Base Game) Rocket Launcher Unlock"))
            itempool.append(world.create_item("(Base Game) Rocket Booster Unlock"))
            itempool.append(world.create_item("(Base Game) Leaf Blower Unlock"))
            itempool.append(world.create_item("(Base Game) Cable Unlock"))
            itempool.append(world.create_item("(Base Game) Vehicle Thruster Unlock"))
            itempool.append(world.create_item("(Base Game) Nitroglycerin Unlock"))
            itempool.append(world.create_item("(Base Game) Hunting Rifle Unlock"))
            itempool.append(world.create_item("(Base Game) BlueTide Unlock"))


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

        if world.options.StartingTool:

            amount = min(world.options.AmountTools.value, len(item_name_groups["Time Camper Tools"]))
            startingtools = list(item_name_groups["Time Camper Tools"])

            for number in range(amount):
                chosentool = world.random.choice(startingtools)

                startingtools.remove(chosentool)

                world.push_precollected(world.create_item(chosentool))
                rolled_tools.add(chosentool)

            for leftover in startingtools:
                itempool.append(world.create_item(leftover))


        else:
            world.push_precollected(world.create_item("(Time Campers) Sledge Hammer Unlock"))
            world.push_precollected(world.create_item("(Time Campers) Spraycan Unlock"))
            world.push_precollected(world.create_item("(Time Campers) Extinguisher Unlock"))

            rolled_tools.update([
                "(Time Campers) Sledge Hammer Unlock",
                "(Time Campers) Spraycan Unlock",
                "(Time Campers) Extinguisher Unlock"
            ])

            itempool.append(world.create_item("(Time Campers) Gunpowder Barrel Unlock"))
            itempool.append(world.create_item("(Time Campers) Blow Lamp Unlock"))
            itempool.append(world.create_item("(Time Campers) Shotgun Unlock"))
            itempool.append(world.create_item("(Time Campers) Plank Unlock"))
            itempool.append(world.create_item("(Time Campers) Rope Unlock"))
            itempool.append(world.create_item("(Time Campers) Dynamite Unlock"))
            itempool.append(world.create_item("(Time Campers) Dynamite Bundle Unlock"))
            itempool.append(world.create_item("(Time Campers) Revolver Unlock"))
            itempool.append(world.create_item("(Time Campers) TNT Unlock"))
            itempool.append(world.create_item("(Time Campers) Rifle Unlock"))
            itempool.append(world.create_item("(Time Campers) Horse Punch Unlock"))

#   ----

    if not world.options.StartingLevel:
        if "Base Campaign" in world.options.CampaignSelection:
            base_levels = list(item_name_groups["All Base Game Levels"])

            world.push_precollected(world.create_item("Old Building Problem Unlock"))
            base_levels.remove("Old Building Problem Unlock")

            for level in base_levels:
                itempool.append(world.create_item(level))


        if "Time Campers" in world.options.CampaignSelection:
            base_levels = list(item_name_groups["All Time Camper Levels"])

            world.push_precollected(world.create_item("Stocking Up Unlock"))
            item_group_list["All Time Camper Levels"].remove("Stocking Up Unlock")

            for level in base_levels:
                itempool.append(world.create_item(level))


    else:
        all_levels = []
        if "Base Campaign" in world.options.CampaignSelection:
            base_levels = list(item_name_groups["All Base Game Levels"])
            all_levels.extend(base_levels)

        if "Time Campers" in world.options.CampaignSelection:
            base_levels = list(item_name_groups["All Time Camper Levels"])
            all_levels.extend(base_levels)

        amountlevels = world.options.AmountLevels.value
        available_levels = []
        locked_levels = []

        active_level_requirements = {
            level: reqs for level, reqs in Level_Requirements.items()
            if level in all_levels
        }

#   required_groups can equal nothing, which means no tools needed
        for level, required_groups in active_level_requirements.items():
            if level not in available_levels and level not in locked_levels:

                if all(sum(1 for tool in group if tool in rolled_tools) >= min_needed for group, min_needed in required_groups):
                    available_levels.append(level)
                else:
                    locked_levels.append(level)

#   Prevent more levels then there are enabled if not all campaigns are on
        amountlevels = max(0, min(amountlevels, len(available_levels) + len(locked_levels)))

#   Only takes avaible (in logic with tools selected) and if too many gives locked, creates all others
        for number in range(amountlevels):
            if available_levels:
                chosenlevel = world.random.choice(available_levels)
                available_levels.remove(chosenlevel)
            else:
                chosenlevel = world.random.choice(locked_levels)
                locked_levels.remove(chosenlevel)

            world.push_precollected(world.create_item(chosenlevel))

        for leftover in available_levels:
            itempool.append(world.create_item(leftover))

        for leftover in locked_levels:
            itempool.append(world.create_item(leftover))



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