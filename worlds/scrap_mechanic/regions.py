from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import ScrapMechanicWorld


def create_and_connect_regions(world: ScrapMechanicWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

# Creates all regions
def create_all_regions(world: ScrapMechanicWorld) -> None:

    # World
    ship = Region("Crashed Ship", world.player, world.multiworld) # Sphere 1 Locations
    mechanic_station = Region("Mechanic Station", world.player, world.multiworld) # Sphere 2
    basicfarm = Region("Basic Farm", world.player, world.multiworld)
    goodfarm = Region("Good Farm", world.player, world.multiworld)
    startingvehicle = Region("Starting Vehicle", world.player, world.multiworld)
    basicvehicle = Region("Basic Vehicle", world.player, world.multiworld)
    goodvechicle = Region("Good Vehicle", world.player, world.multiworld)
    earlytrader = Region("Early Trader", world.player, world.multiworld)
    trader = Region("Trader", world.player, world.multiworld)
    earlymining = Region("Early Mining", world.player, world.multiworld)
    mining = Region("Mining", world.player, world.multiworld)

    craftbot = Region("Craftbot", world.player, world.multiworld)
    refinebot = Region("Refinebot", world.player, world.multiworld)
    cookbot = Region("Cookbot", world.player, world.multiworld)
    dressbot = Region("Dressbot", world.player, world.multiworld)
    schematicbot = Region("Schematicbot", world.player, world.multiworld)

    lift = Region("Lift", world.player, world.multiworld)
    sledgehammer = Region("Sledge Hammer", world.player, world.multiworld)
    scrapspudgun = Region("Scrap Spud Gun", world.player, world.multiworld)
    spudgun = Region("Spud Gun", world.player, world.multiworld)
    bettergun = Region("Better Gun", world.player, world.multiworld)

    metal1 = Region("Metal 1", world.player, world.multiworld)
    metal2 = Region("Metal 2", world.player, world.multiworld)
    metal3 = Region("Metal 3", world.player, world.multiworld)
    wood1 = Region("Wood 1", world.player, world.multiworld)
    wood2 = Region("Wood 2", world.player, world.multiworld)
    wood3 = Region("Wood 3", world.player, world.multiworld)

    glass = Region("Glass", world.player, world.multiworld)
    ember = Region("Ember", world.player, world.multiworld)
    honeycomb = Region("Honeycomb", world.player, world.multiworld)
    crudeoil = Region("Crude Oil", world.player, world.multiworld)
    chemicals = Region("Chemicals", world.player, world.multiworld)

    cotton = Region("Harvest Cotton", world.player, world.multiworld)
    pigment = Region("Harvest Pigment Flowers", world.player, world.multiworld)
    potato = Region("Harvest Potatoes", world.player, world.multiworld)
    tomato = Region("Package Tomatoes", world.player, world.multiworld)
    carrot = Region("Package Carrots", world.player, world.multiworld)
    redbeet = Region("Package Redbeets", world.player, world.multiworld)
    banana = Region("Package Bananas", world.player, world.multiworld)
    chili = Region("Harvest Chilies", world.player, world.multiworld)
    blueberry = Region("Package Blueberries", world.player, world.multiworld)
    orange = Region("Package Oranges", world.player, world.multiworld)
    broccoli = Region("Package Broccoli", world.player, world.multiworld)
    pineapple = Region("Package Pineapples", world.player, world.multiworld)

    mainquest1 = Region("Main Quest 1", world.player, world.multiworld)
    mainquest2 = Region("Main Quest 2", world.player, world.multiworld)
    mainquest3 = Region("Main Quest 3", world.player, world.multiworld)
    mainquest4 = Region("Main Quest 4", world.player, world.multiworld)
    mainquest5 = Region("Main Quest 5", world.player, world.multiworld)
    mainquest6 = Region("Main Quest 6", world.player, world.multiworld)
    mainquest7 = Region("Main Quest 7", world.player, world.multiworld)
    mainquest8 = Region("Main Quest 8", world.player, world.multiworld)
    mainquest9 = Region("Main Quest 9", world.player, world.multiworld)
    mainquest10 = Region("Main Quest 10", world.player, world.multiworld)
    mainquest11 = Region("Main Quest 11", world.player, world.multiworld)
    mainquest12 = Region("Main Quest 12", world.player, world.multiworld)
    mainquest13 = Region("Main Quest 13", world.player, world.multiworld)
    mainquest14 = Region("Main Quest 14", world.player, world.multiworld)

    # Lists all regions
    regions = [

        ship,
        mechanic_station,
        basicfarm,
        goodfarm,
        startingvehicle,
        basicvehicle,
        goodvechicle,
        earlytrader,
        trader,
        earlymining,
        mining,

        craftbot,
        refinebot,
        cookbot,
        dressbot,
        schematicbot,

        lift,
        sledgehammer,
        scrapspudgun,
        spudgun,
        bettergun,

        metal1,
        metal2,
        metal3,
        wood1,
        wood2,
        wood3,

        glass,
        ember,
        honeycomb,
        crudeoil,
        chemicals,

        cotton,
        pigment,
        potato,
        tomato,
        carrot,
        redbeet,
        banana,
        chili,
        blueberry,
        orange,
        broccoli,
        pineapple,

        mainquest1,
        mainquest2,
        mainquest3,
        mainquest4,
        mainquest5,
        mainquest6,
        mainquest7,
        mainquest8,
        mainquest9,
        mainquest10,
        mainquest11,
        mainquest12,
        mainquest13,
        mainquest14,

    ]

#--- Creates regions if option is enabled

    for i in range(1, world.options.GrowlabAmount + 1):
        growlab = Region(f"Grow Lab {i}", world.player, world.multiworld)
        regions.append(growlab)



    if world.options.SupplyQuestSanity:
        easysupply = Region("Easy Supply Quest", world.player, world.multiworld)
        hardsupply = Region("Hard Supply Quest", world.player, world.multiworld)

        regions.append(easysupply)
        regions.append(hardsupply)


    if world.options.SideQuestSanity:
        sidequests = Region("Side Quests", world.player, world.multiworld)

        regions.append(sidequests)


    if world.options.FarmerQuestSanity:
        farmquest = Region("Farmer Quests", world.player, world.multiworld)

        regions.append(farmquest)


    if world.options.ScrapperQuestSanity:
        scrapperquest = Region("Scrapper Quests", world.player, world.multiworld)

        regions.append(scrapperquest)


    if world.options.BadBotSanity:
        earlybots= Region("Early Bots", world.player, world.multiworld)
        totebots= Region("Totebots", world.player, world.multiworld)
        tapebots= Region("Tapebots", world.player, world.multiworld)
        farmbot= Region("Farmbot", world.player, world.multiworld)
        undergroundbots= Region("Under Ground Bots", world.player, world.multiworld)

        regions.append(earlybots)
        regions.append(totebots)
        regions.append(tapebots)
        regions.append(farmbot)
        regions.append(undergroundbots)


    if world.options.TraderSanity:
        tradefarmers = Region("Trade Farmers", world.player, world.multiworld)

        regions.append(tradefarmers)


    if world.options.InitialSchematics:
        initialschem =Region("Initial Schematics", world.player, world.multiworld)

        regions.append(initialschem)


    if world.options.SchematicBoxes:
        schematicboxes =Region("Schematic Boxes", world.player, world.multiworld)

        regions.append(schematicboxes)




# -------------


# Adds all regions to list
    world.multiworld.regions += regions

# Renames the objects we lost creating them
def connect_regions(world: ScrapMechanicWorld) -> None:

    ship = world.get_region("Crashed Ship")
    mechanic_station = world.get_region("Mechanic Station")
    basicfarm = world.get_region("Basic Farm")
    goodfarm = world.get_region("Good Farm")
    startingvehicle = world.get_region("Starting Vehicle")
    basicvehicle = world.get_region("Basic Vehicle")
    goodvechicle = world.get_region("Good Vehicle")
    earlytrader = world.get_region("Early Trader")
    trader = world.get_region("Trader")
    earlymining = world.get_region("Early Mining")
    mining = world.get_region("Mining")

    craftbot = world.get_region("Craftbot")
    refinebot = world.get_region("Refinebot")
    cookbot = world.get_region("Cookbot")
    dressbot = world.get_region("Dressbot")
    schematicbot = world.get_region("Schematicbot")

    lift = world.get_region("Lift")
    sledgehammer = world.get_region("Sledge Hammer")
    scrapspudgun = world.get_region("Scrap Spud Gun")
    spudgun = world.get_region("Spud Gun")
    bettergun = world.get_region("Better Gun")

    metal1 = world.get_region("Metal 1")
    metal2 = world.get_region("Metal 2")
    metal3 = world.get_region("Metal 3")
    wood1 = world.get_region("Wood 1")
    wood2 = world.get_region("Wood 2")
    wood3 = world.get_region("Wood 3")

    glass = world.get_region("Glass")
    ember = world.get_region("Ember")
    honeycomb = world.get_region("Honeycomb")
    crudeoil = world.get_region("Crude Oil")
    chemicals = world.get_region("Chemicals")

    cotton = world.get_region("Harvest Cotton")
    pigment = world.get_region("Harvest Pigment Flowers")
    potato = world.get_region("Harvest Potatoes")
    tomato = world.get_region("Package Tomatoes")
    carrot = world.get_region("Package Carrots")
    redbeet = world.get_region("Package Redbeets")
    banana = world.get_region("Package Bananas")
    chili = world.get_region("Harvest Chilies")
    blueberry = world.get_region("Package Blueberries")
    orange = world.get_region("Package Oranges")
    broccoli = world.get_region("Package Broccoli")
    pineapple = world.get_region("Package Pineapples")

    mainquest1 = world.get_region("Main Quest 1")
    mainquest2 = world.get_region("Main Quest 2")
    mainquest3 = world.get_region("Main Quest 3")
    mainquest4 = world.get_region("Main Quest 4")
    mainquest5 = world.get_region("Main Quest 5")
    mainquest6 = world.get_region("Main Quest 6")
    mainquest7 = world.get_region("Main Quest 7")
    mainquest8 = world.get_region("Main Quest 8")
    mainquest9 = world.get_region("Main Quest 9")
    mainquest10 = world.get_region("Main Quest 10")
    mainquest11 = world.get_region("Main Quest 11")
    mainquest12 = world.get_region("Main Quest 12")
    mainquest13 = world.get_region("Main Quest 13")
    mainquest14 = world.get_region("Main Quest 14")


    # Connects the regions
    ship.connect(mechanic_station, "Crashed Ship to Mechanic Station")
    mechanic_station.connect(basicfarm, "Mechanic Station to Basic Farm")
    basicfarm.connect(goodfarm, "Basic Farm to Good Farm")
    ship.connect(startingvehicle, "Crashed Ship to Starting Vehicle")
    startingvehicle.connect(basicvehicle, "Starting Vehicle to Basic Vehicle")
    basicvehicle.connect(goodvechicle, "Basic Vehicle to Good Vehicle")
    startingvehicle.connect(earlytrader, "Starting Vehicle to Early Trader")
    basicvehicle.connect(trader, "Basic Vehicle to Trader")
    goodvechicle.connect(earlymining, "Good Vehicle to Early Mining") # Edit first region later probably
    earlymining.connect(mining, "Early Mining to Mining")

    mechanic_station.connect(craftbot, "Mechanic Station to Craftbot")
    metal1.connect(refinebot, "Metal 1 to Refinebot")
    metal2.connect(cookbot, "Metal 2 to Cookbot")
    mechanic_station.connect(dressbot, "Metal 2 to Dressbot")
    craftbot.connect(schematicbot, "Craftbot to Schematicbot")

    ship.connect(lift, "Crashed Ship to Lift")
    ship.connect(sledgehammer, "Crashed Ship to Sledge Hammer")

    craftbot.connect(metal1, "Craftbot to Metal 1")
    metal1.connect(metal2, "Metal 1 to Metal 2")
    craftbot.connect(wood1, "Craftbot to Wood 1")
    wood1.connect(wood2, "Wood 1 to Wood 2")

    basicfarm.connect(cotton, "Basic Farm to Harvest Cotton")
    basicfarm.connect(pigment, "Basic Farm to Harvest Pigment Flowers")
    basicfarm.connect(potato, "Basic Farm to Harvest Potatoes")
    basicfarm.connect(tomato, "Basic Farm to Package Tomatoes")
    basicfarm.connect(carrot, "Basic Farm to Package Carrots")

    goodfarm.connect(redbeet, "Basic Farm to Package Redbeets")
    goodfarm.connect(banana, "Good Farm to Package Bananas")
    goodfarm.connect(chili, "Good Farm to Harvest Chilies")
    goodfarm.connect(blueberry, "Good Farm to Package Blueberries")
    goodfarm.connect(orange, "Good Farm to Package Oranges")
    goodfarm.connect(broccoli, "Good Farm to Package Broccoli")
    goodfarm.connect(pineapple, "Good Farm to Package Pineapples")


    craftbot.connect(mainquest1, "Craftbot to Main Quest 1")
    mainquest1.connect(mainquest2, "Main Quest 1 to Main Quest 2")
    mainquest2.connect(mainquest3, "Main Quest 2 to Main Quest 3")
    mainquest3.connect(mainquest4, "Main Quest 3 to Main Quest 4")
    mainquest4.connect(mainquest5, "Main Quest 4 to Main Quest 5")
    mainquest5.connect(mainquest6, "Main Quest 5 to Main Quest 6")
    mainquest6.connect(mainquest7, "Main Quest 6 to Main Quest 7")
    mainquest7.connect(mainquest8, "Main Quest 7 to Main Quest 8")
    mainquest8.connect(mainquest9, "Main Quest 8 to Main Quest 9")
    mainquest9.connect(mainquest10, "Main Quest 9 to Main Quest 10")
    mainquest10.connect(mainquest11, "Main Quest 10 to Main Quest 11")
    mainquest11.connect(mainquest12, "Main Quest 11 to Main Quest 12")
    mainquest12.connect(mainquest13, "Main Quest 12 to Main Quest 13")
    mainquest13.connect(mainquest14, "Main Quest 13 to Main Quest 14")




    for i in range(1, world.options.GrowlabAmount + 1):
        if i == 1:
            growlab_1 = world.get_region("Grow Lab 1")
            mechanic_station.connect(growlab_1, "Mechanic Station to Grow Lab 1")
            continue

        if i == 7:
            break

        growlab_1 = world.get_region(f"Grow Lab {i}")
        growlab_2 = world.get_region(f"Grow Lab {i+1}")

        growlab_1.connect(growlab_2, f"Grow Lab {i} to Grow Lab {i+1}")


    if world.options.SupplyQuestSanity:
        easysupply = world.get_region("Easy Supply Quest")
        hardsupply = world.get_region("Hard Supply Quest")

        basicfarm.connect(easysupply, "Basic Farm to Easy Supply Quest")
        goodfarm.connect(hardsupply, "Good Farm to Hard Supply Quest")


    if world.options.SideQuestSanity:
        sidequests = world.get_region("Side Quests")

        goodvechicle.connect(sidequests, "Good Vehicle to Easy Supply Quest")


    if world.options.FarmerQuestSanity:
        farmquest = world.get_region("Farmer Quests")

        goodvechicle.connect(farmquest, "Good Vehicle to Farmer Quests")


    if world.options.ScrapperQuestSanity:
        scrapperquest = world.get_region("Scrapper Quests")

        goodvechicle.connect(scrapperquest, "Good Vehicle to Scrapper Quests")


    if world.options.BadBotSanity:
        earlybots = world.get_region("Early Bots")
        totebots = world.get_region("Totebots")
        tapebots = world.get_region("Tapebots")
        farmbot = world.get_region("Farmbot")
        undergroundbots = world.get_region("Under Ground Bots")

        ship.connect(earlybots, "Crashed Ship to Early Bots")
        ship.connect(totebots, "Crashed Ship to Totebots")
        ship.connect(tapebots, "Crashed Ship to Tapebots")
        ship.connect(farmbot, "Crashed Ship to Farmbot")
        goodvechicle.connect(undergroundbots, "Good Vehicle to Under Ground Bots")


    if world.options.TraderSanity:
        tradefarmers = world.get_region("Trade Farmers")

        trader.connect(tradefarmers, "Trader to Trade Farmers")


    if world.options.SpudGunSanity:
        ship.connect(scrapspudgun, "Crashed Ship to Scrap Spud Gun")
        ship.connect(spudgun, "Crashed Ship to Spud Gun")
        ship.connect(bettergun, "Crashed Ship to Better Gun")

    else:
        sledgehammer.connect(scrapspudgun, "Sledge Hammer to Scrap Spud Gun")
        scrapspudgun.connect(spudgun, "Scrap Spud Gun to Spud Gun")
        spudgun.connect(bettergun, "Spud Gun to Better Gun")


    if world.options.InitialSchematics:
        initialschem = world.get_region("Initial Schematics")

        schematicbot.connect(initialschem, "Schematicbot to Initial Schematics")

    if world.options.SchematicBoxes:
        schematicboxes = world.get_region("Schematic Boxes")

        schematicbot.connect(schematicboxes, "Schematicbot to Schematic Boxes")

    if world.options.MineSanity:
        metal2.connect(metal3, "Metal 2 to Metal 3")
        wood2.connect(wood3, "Wood 2 to Wood 3")
    else:
        metal2.connect(metal3, "Metal 2 to Metal 3")
        wood2.connect(wood3, "Wood 2 to Wood 3")










