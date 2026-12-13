from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.field_resolvers import FromOption
from rule_builder.rules import Has, HasGroup, Rule, True_
from .options import GrowlabAmount

if TYPE_CHECKING:
    from .world import ScrapMechanicWorld


def set_all_rules(world: ScrapMechanicWorld) -> None:

    set_all_entrance_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: ScrapMechanicWorld) -> None:

    mechanic_station = world.get_entrance("Crashed Ship to Mechanic Station")
    basicfarm = world.get_entrance("Mechanic Station to Basic Farm")
    goodfarm = world.get_entrance("Basic Farm to Good Farm")
    startingvehicle = world.get_entrance("Crashed Ship to Starting Vehicle")
    basicvehicle = world.get_entrance("Starting Vehicle to Basic Vehicle")
    goodvechicle = world.get_entrance("Basic Vehicle to Good Vehicle")
    earlytrader = world.get_entrance("Starting Vehicle to Early Trader")
    trader = world.get_entrance("Basic Vehicle to Trader")
    earlymining = world.get_entrance("Good Vehicle to Early Mining")
    mining = world.get_entrance("Early Mining to Mining")

    craftbot = world.get_entrance("Mechanic Station to Craftbot")
    refinebot = world.get_entrance("Metal 1 to Refinebot")
    cookbot = world.get_entrance("Metal 2 to Cookbot")
    dressbot = world.get_entrance("Metal 2 to Dressbot")
    schematicbot = world.get_entrance("Basic Vehicle to Schematicbot")

    lift = world.get_entrance("Crashed Ship to Lift")
    sledgehammer = world.get_entrance("Crashed Ship to Sledge Hammer")

    metal1 = world.get_entrance("Crashed Ship to Metal 1")
    metal2 = world.get_entrance("Crashed Ship to Metal 2")
    metal3 = world.get_entrance("Crashed Ship to Metal 3")
    wood1 = world.get_entrance("Crashed Ship to Wood 1")
    wood2 = world.get_entrance("Crashed Ship to Wood 2")
    wood3 = world.get_entrance("Crashed Ship to Wood 3")

    glass = world.get_entrance("Crashed Ship to Glass")
    ember = world.get_entrance("Crashed Ship to Ember")
    honeycomb = world.get_entrance("Crashed Ship to Honeycomb")
    crudeoil = world.get_entrance("Crashed Ship to Crude Oil")
    chemicals = world.get_entrance("Crashed Ship to Chemicals")

    cotton = world.get_entrance("Basic Farm to Harvest Cotton")
    pigment = world.get_entrance("Basic Farm to Harvest Pigment Flowers")
    potato = world.get_entrance("Basic Farm to Harvest Potatoes")
    tomato = world.get_entrance("Basic Farm to Package Tomatoes")
    carrot = world.get_entrance("Basic Farm to Package Carrots")
    redbeet = world.get_entrance("Basic Farm to Package Redbeets")

    banana = world.get_entrance("Good Farm to Package Bananas")
    chili = world.get_entrance("Good Farm to Harvest Chilies")
    blueberry = world.get_entrance("Good Farm to Package Blueberries")
    orange = world.get_entrance("Good Farm to Package Oranges")
    broccoli = world.get_entrance("Good Farm to Package Broccoli")
    pineapple = world.get_entrance("Good Farm to Package Pineapples")

    mainquest1 = world.get_entrance("Crashed Ship to Main Quest 1")
    mainquest2 = world.get_entrance("Crashed Ship to Main Quest 2")
    mainquest3 = world.get_entrance("Crashed Ship to Main Quest 3")
    mainquest4 = world.get_entrance("Crashed Ship to Main Quest 4")
    mainquest5 = world.get_entrance("Crashed Ship to Main Quest 5")
    mainquest6 = world.get_entrance("Crashed Ship to Main Quest 6")
    mainquest7 = world.get_entrance("Crashed Ship to Main Quest 7")
    mainquest8 = world.get_entrance("Crashed Ship to Main Quest 8")
    mainquest9 = world.get_entrance("Crashed Ship to Main Quest 9")


    if world.options.SpudGunSanity:
        scrapspudgun = world.get_entrance("Crashed Ship to Scrap Spud Gun")
        spudgun = world.get_entrance("Crashed Ship to Spud Gun")
        bettergun = world.get_entrance("Crashed Ship to Better Gun")

    else:
        scrapspudgun = world.get_entrance("Sledge Hammer to Scrap Spud Gun")
        spudgun = world.get_entrance("Scrap Spud Gun to Spud Gun")
        bettergun = world.get_entrance("Spud Gun to Better Gun")


# --------
# Every Constant Rule/Required elsewhere, like packing or spud guns
    if world.options.RandomizePlantUnlocks:
        pickpotato = Has("Potato Seed Unlock") & Has("Sledge Hammer Unlock")
    else:
        pickpotato = Has("Sledge Hammer Unlock")

    rulecraftbot = Has("Craftbot Unlock")
    rulemetal = Has("Metal Block Level 1 Schematic") & rulecraftbot
    rulemetal2 = Has("Metal Block Level 2 Schematic") & rulemetal


    rulebasicfarm = (HasGroup("Spud Guns", count=1) & pickpotato | Has("Sledge Hammer Unlock"))
    rulegoodfarm = (HasGroup("Spud Guns", count=3) & pickpotato & HasGroup("Farm Parts", count=20) & HasGroup("Scare Items", count=1) & Has("Sledge Hammer Unlock")) & rulecraftbot
    rulestartingvehicle = (HasGroup("Wheels", count=1) | Has("Scrap Wheel Schematic")) & (HasGroup("Engines", count=1) | Has("Scrap Gas Engine Schematic")) & (HasGroup("Driving Seats", count=1) | Has("Scrap Driver's Seat Schematic")) & Has("Bearing Schematic") & Has("Connect Tool Schematic") & Has("Gasoline Schematic")
    rulebasicvehicle = HasGroup("Wheels", count=1) & HasGroup("Engines", count=1) & HasGroup("Driving Seats", count=1) & HasGroup("Early Blocks", count=1) & rulecraftbot
    rulegoodvechicle = HasGroup("Wheels", count=3) & Has("Sand Block Schematic") & rulemetal2 & HasGroup("Early Blocks", count=2) & HasGroup("Good Blocks", count=3)
    ruletrader = True_() # No Idea, leave True

    rulerefinebot = Has("Refinebot Unlock") & rulemetal & Has("Resource Collector Unlock")
    rulecookbot = Has("Cookbot Unlock") & rulemetal2
    ruledressbot = Has("Dressbot Unlock") & rulemetal2
    ruleschematicbot = Has("Schematic Bot Unlock") & rulestartingvehicle


    if world.options.MineSanity >= 1:
        ruleearlymining = Has("Plasma Drill Schematic") & (Has("Button Schematic") | Has("Switch Schematic"))
        rulemining = HasGroup("Mine Parts", count=14)
    else:
        ruleearlymining =(Has("Button Schematic") | Has("Switch Schematic"))
        rulemining = HasGroup("Mine Parts", count=8) # Will be a problem


    world.set_rule(mechanic_station, True_()) # I see nothing preventing access here
    world.set_rule(basicfarm, rulebasicfarm)
    world.set_rule(goodfarm, rulegoodfarm)
    world.set_rule(startingvehicle, rulestartingvehicle)
    world.set_rule(basicvehicle, rulebasicvehicle)
    world.set_rule(goodvechicle, rulegoodvechicle)
    world.set_rule(earlytrader, True_()) # I see nothing past starting vechicle blocking acces here, packing is in plant regions
    world.set_rule(trader, ruletrader)
    world.set_rule(earlymining, ruleearlymining)
    world.set_rule(mining, rulemining)

    world.set_rule(craftbot, rulecraftbot)
    world.set_rule(refinebot, rulerefinebot)
    world.set_rule(cookbot, rulecookbot)
    world.set_rule(dressbot, ruledressbot)
    world.set_rule(schematicbot, ruleschematicbot)


# --------


    if world.options.GrowlabAmount >= 1:
        growlab_1 = world.get_entrance("Mechanic Station to Grow Lab 1")
        rulegrowlab_1 =  Has("Grow Lab Key 1") & HasGroup("Spud Guns", count=1) & Has("Potato Seed Unlock") & Has("Sledge Hammer Unlock")
        world.set_rule(growlab_1, rulegrowlab_1)

        if not world.options.RandomizePlantUnlocks:
            packcarrot = rulegrowlab_1
    else:
        if not world.options.RandomizePlantUnlocks:
            packcarrot = Has("Carrot Seed Unlock")

    if world.options.GrowlabAmount >= 2:
        growlab_2 = world.get_entrance("Grow Lab 1 to Grow Lab 2")
        rulegrowlab_2 = Has("Grow Lab Key 2")
        world.set_rule(growlab_2, rulegrowlab_2)

        if not world.options.RandomizePlantUnlocks:
            packredbeet = rulegrowlab_2
    else:
        if not world.options.RandomizePlantUnlocks:
            packredbeet = Has("Redbeet Seed Unlock")

    if world.options.GrowlabAmount >= 3:
        growlab_3 = world.get_entrance("Grow Lab 2 to Grow Lab 3")
        rulegrowlab_3 = Has("Grow Lab Key 3")
        world.set_rule(growlab_3, rulegrowlab_3)

        if not world.options.RandomizePlantUnlocks:
            packbanana = rulegrowlab_3
    else:
        if not world.options.RandomizePlantUnlocks:
            packbanana = Has("Banana Seed Unlock")

    if world.options.GrowlabAmount >= 4:
        growlab_4 = world.get_entrance("Grow Lab 3 to Grow Lab 4")
        rulegrowlab_4 = Has("Grow Lab Key 4")
        world.set_rule(growlab_4, rulegrowlab_4)

        if not world.options.RandomizePlantUnlocks:
            packblueberry = rulegrowlab_4
    else:
        if not world.options.RandomizePlantUnlocks:
            packblueberry = Has("Blueberry Seed Unlock")

    if world.options.GrowlabAmount >= 5:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")
        rulegrowlab_5 = Has("Grow Lab Key 5")
        world.set_rule(growlab_5, rulegrowlab_5)

        if not world.options.RandomizePlantUnlocks:
            packorange = rulegrowlab_5
    else:
        if not world.options.RandomizePlantUnlocks:
            packorange = Has("Orange Seed Unlock")

    if world.options.GrowlabAmount >= 6:
        growlab_6 = world.get_entrance("Grow Lab 5 to Grow Lab 6")
        rulegrowlab_6 = Has("Grow Lab Key 6")
        world.set_rule(growlab_6, rulegrowlab_6)

        if not world.options.RandomizePlantUnlocks:
            packbroccoli = rulegrowlab_6
    else:
        if not world.options.RandomizePlantUnlocks:
            packbroccoli = Has("Broccoli Seed Unlock")

    if world.options.GrowlabAmount == 7:
        growlab_7 = world.get_entrance("Grow Lab 6 to Grow Lab 7")
        rulegrowlab_7 = Has("Grow Lab Key 7")
        world.set_rule(growlab_7, rulegrowlab_7)

        if not world.options.RandomizePlantUnlocks:
            packpineapple = rulegrowlab_7
    else:
        if not world.options.RandomizePlantUnlocks:
            packpineapple = Has("Pineapple Seed Unlock")


    if world.options.RandomizePlantUnlocks:
        pickcotton = Has("Cotton Seed Unlock")
        pickpigment = Has("Pigment Flower Seed Unlock")
        pickpotato = Has("Potato Seed Unlock")
        packtomato = Has("Tomato Seed Unlock")
        packcarrot = Has("Carrot Seed Unlock")
        packredbeet = Has("Redbeet Seed Unlock")

        packbanana = Has("Banana Seed Unlock")
        pickchili = Has("Chili Seed Unlock")
        packblueberry = Has("Blueberry Seed Unlock")
        packorange = Has("Orange Seed Unlock")
        packbroccoli = Has("Broccoli Seed Unlock")
        packpineapple = Has("Pineapple Seed Unlock")
    else:
        pickcotton = True_()
        pickpigment = True_()
        pickpotato = True_()
        packtomato = True_()

    world.set_rule(cotton, pickcotton)
    world.set_rule(pigment, pickpigment)
    world.set_rule(potato, pickpotato)
    world.set_rule(tomato, packtomato)
    world.set_rule(carrot, packcarrot)
    world.set_rule(redbeet, packredbeet)
    world.set_rule(banana, packbanana)
    world.set_rule(chili, pickchili)
    world.set_rule(blueberry, packblueberry)
    world.set_rule(orange, packorange)
    world.set_rule(broccoli, packbroccoli)
    world.set_rule(pineapple, packpineapple)


    if world.options.MainQuestSanity == 2:
        quest1 = world.get_entrance("Craftbot to Main Quest 1")
        quest2 = world.get_entrance("Main Quest 1 to Main Quest 2")
        quest3 = world.get_entrance("Main Quest 2 to Main Quest 3")
        quest4 = world.get_entrance("Main Quest 3 to Main Quest 4")
        quest5 = world.get_entrance("Main Quest 4 to Main Quest 5")
        quest6 = world.get_entrance("Main Quest 5 to Main Quest 6")
        quest7 = world.get_entrance("Main Quest 6 to Main Quest 7")
        quest8 = world.get_entrance("Main Quest 7 to Main Quest 8")
        quest9 = world.get_entrance("Main Quest 8 to Main Quest 9")
        quest10 = world.get_entrance("Main Quest 9 to Main Quest 10")
        quest11 = world.get_entrance("Main Quest 10 to Main Quest 11")
        quest12 = world.get_entrance("Main Quest 11 to Main Quest 12")
        quest13 = world.get_entrance("Main Quest 12 to Main Quest 13")
        quest14 = world.get_entrance("Main Quest 13 to Main Quest 14")

        world.set_rule(quest1, Has("Craftbot Unlock") & Has("Sledge Hammer Unlock"))
        world.set_rule(quest2, Has("Grow Lab Key 5"))
        world.set_rule(quest3, Has("Grow Lab Key 5"))
        world.set_rule(quest4, Has("Grow Lab Key 5"))
        world.set_rule(quest5, Has("Grow Lab Key 5"))
        world.set_rule(quest6, Has("Grow Lab Key 5"))
        world.set_rule(quest7, Has("Grow Lab Key 5"))
        world.set_rule(quest8, Has("Grow Lab Key 5"))
        world.set_rule(quest9, Has("Grow Lab Key 5"))
        world.set_rule(quest10, Has("Grow Lab Key 5"))
        world.set_rule(quest11, Has("Grow Lab Key 5"))
        world.set_rule(quest12, Has("Grow Lab Key 5"))
        world.set_rule(quest13, Has("Grow Lab Key 5"))
        world.set_rule(quest14, Has("Grow Lab Key 5"))


    if world.options.SupplyQuestSanity == 2:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.SideQuestSanity:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.FarmerQuestSanity:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.ScrapperQuestSanity:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.BuildBotSanity:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.Schembot:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.BadBotSanity:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.TraderSanity == 2:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.MineSanity == 2:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.GarmentSanity:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.SpudGunSanity:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.KeySanity:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.InitialSchematics:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))


    if world.options.SchematicBoxes:
        growlab_5 = world.get_entrance("Grow Lab 4 to Grow Lab 5")

        world.set_rule(growlab_5, Has("Grow Lab Key 5"))



def set_all_location_rules(world: ScrapMechanicWorld) -> None:

    if world.options.RandomizePlantUnlocks:
        cottonplant = world.get_location("Cotton Plant")
        world.set_rule(cottonplant, Has("Cotton Seed Unlock"))

        cottonplant = world.get_location("Pigment Flower")
        world.set_rule(cottonplant, Has("Pigment Flower Seed Unlock"))

        cottonplant = world.get_location("Potato Plant")
        world.set_rule(cottonplant, Has("Potato Seed Unlock"))

        cottonplant = world.get_location("Tomato Plant")
        world.set_rule(cottonplant, Has("Tomato Seed Unlock"))

        cottonplant = world.get_location("Carrot Plant")
        world.set_rule(cottonplant, Has("Carrot Seed Unlock"))

        cottonplant = world.get_location("Redbeet Plant")
        world.set_rule(cottonplant, Has("Redbeet Seed Unlock"))

        cottonplant = world.get_location("Banana Plant")
        world.set_rule(cottonplant, Has("Banana Seed Unlock"))

        cottonplant = world.get_location("Chili Plant")
        world.set_rule(cottonplant, Has("Chili Seed Unlock"))

        cottonplant = world.get_location("Blueberry Plant")
        world.set_rule(cottonplant, Has("Blueberry Seed Unlock"))

        cottonplant = world.get_location("Orange Plant")
        world.set_rule(cottonplant, Has("Orange Seed Unlock"))

        cottonplant = world.get_location("Broccoli Plant")
        world.set_rule(cottonplant, Has("Broccoli Seed Unlock"))

        cottonplant = world.get_location("Pineapple Plant")
        world.set_rule(cottonplant, Has("Pineapple Seed Unlock"))




def set_completion_condition(world: ScrapMechanicWorld) -> None:

    # Later Goals
    # Trash Bot, Main Quest line completion, All quests completion, Mining Island Reached (in the questline)
    # Build The Watchtower, Build the Second Watchtower, Reach 10,000 Points, 100,000, 1,000,000
    # Harvest x Pineapples, Harvest Every Plant, Rescue Baby Woc

    world.set_completion_rule(HasGroup("Growlab Keys", count=FromOption(GrowlabAmount)))