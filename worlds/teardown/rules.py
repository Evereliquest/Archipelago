from __future__ import annotations

import math
from typing import TYPE_CHECKING

from rule_builder.rules import Has, HasGroup, And, True_, AtLeast

if TYPE_CHECKING:
    from .world import TeardownWorld



def set_all_rules(world: TeardownWorld) -> None:

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: TeardownWorld) -> None:
    world.level_rules = {}

    if "Base Campaign" in world.options.CampaignSelection:

        menu_to_oldbuildingproblem = world.get_entrance("Main Menu to Old Building Problem")
        menu_to_leecomputers = world.get_entrance("Main Menu to Lee Computers")
        menu_to_logindevices = world.get_entrance("Main Menu to Login Devices")
        menu_to_makingspace = world.get_entrance("Main Menu to Making Space")
        menu_to_classiccars = world.get_entrance("Main Menu to Classic Cars")
        menu_to_gpsdevices = world.get_entrance("Main Menu to The GPS Devices")
        menu_to_carwash = world.get_entrance("Main Menu to The Car Wash")
        menu_to_heavylifting = world.get_entrance("Main Menu to Heavy Lifting")
        menu_to_tower = world.get_entrance("Main Menu to The Tower")
        menu_to_finearts = world.get_entrance("Main Menu to Fine Arts")
        menu_to_toolup = world.get_entrance("Main Menu to Tool Up")
        menu_to_artreturn = world.get_entrance("Main Menu to Art Return")
        menu_to_covertchaos = world.get_entrance("Main Menu to Covert Chaos")
        menu_to_insurancefraud = world.get_entrance("Main Menu to Insurance Fraud")
        menu_to_bluetidecomputers = world.get_entrance("Main Menu to The BlueTide Computers")
        menu_to_speeddeal = world.get_entrance("Main Menu to The Speed Deal")
        menu_to_wetaffair = world.get_entrance("Main Menu to A Wet Affair")
        menu_to_poweroutage = world.get_entrance("Main Menu to Power Outage")
        menu_to_basemotivationalreminder = world.get_entrance("Main Menu to (Base Game) Motivational Reminder")
        menu_to_assortmentofdishes = world.get_entrance("Main Menu to An Assortment Of Dishes")
        menu_to_flooding = world.get_entrance("Main Menu to Flooding")
        menu_to_chase = world.get_entrance("Main Menu to The Chase")
        menu_to_roborazzi = world.get_entrance("Main Menu to Roborazzi")
        menu_to_secretingredients = world.get_entrance("Main Menu to The Secret Ingredients")
        menu_to_bluetideshortage = world.get_entrance("Main Menu to The BlueTide Shortage")
        menu_to_shippinglogs = world.get_entrance("Main Menu to The Shipping Logs")
        menu_to_alarmsystem = world.get_entrance("Main Menu to The Alarm System")
        menu_to_movingthegoods = world.get_entrance("Main Menu to Moving The Goods")
        menu_to_havocinparaside = world.get_entrance("Main Menu to Havoc In Paradise")
        menu_to_elenasrevenge = world.get_entrance("Main Menu to Elena's Revenge")
        menu_to_truckloadoftrouble = world.get_entrance("Main Menu to Truckload Of Trouble")
        menu_to_ornamentordeal = world.get_entrance("Main Menu to Ornament Ordeal")
        menu_to_quileztools = world.get_entrance("Main Menu to The Quilez Tools")
        menu_to_connectingthedots = world.get_entrance("Main Menu to Connecting The Dots")
        menu_to_pawnshop = world.get_entrance("Main Menu to The Pawn Shop")
        menu_to_droidabduction = world.get_entrance("Main Menu to The Droid Abduction")
        menu_to_maliceinwoonderland = world.get_entrance("Main Menu to Malice In Woonderland")
        menu_to_handlewithcare = world.get_entrance("Main Menu to Handle With Care")
        menu_to_droiddismount = world.get_entrance("Main Menu to Droid Dismount")
        menu_to_finaldiversion = world.get_entrance("Main Menu to The Final Diversion")


        if world.options.ToolUpgrades:
            ruleoldbuildingproblem =    Has("Old Building Problem Unlock")
            ruleleecomputers =          Has("Lee Computers Unlock")
            rulelogindevices =          Has("Login Devices Unlock")
            rulemakingspace =           Has("Making Space Unlock")
            ruleclassiccars =           Has("Classic Cars Unlock")
            rulegpsdevices =            Has("The GPS Devices Unlock")
            rulecarwash =               Has("The Car Wash Unlock")
            ruleheavylifting =          Has("Heavy Lifting Unlock") &                       HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Plank/Cable Unlock", count=1)
            ruletower =                 Has("The Tower Unlock")
            rulefinearts =              Has("Fine Arts Unlock")
            ruletoolup =                Has("Tool Up Unlock") &                            (HasGroup("(Base Game) Wall Opening Tools", count=1) |   HasGroup("(Base Game) Destruction Tools", count=1)) &   HasGroup("(Base Game) Plank/Cable Unlock", count=1)
            ruleartreturn =             Has("Art Return Unlock") &                          Has("(Base Game) Extinguisher Unlock")
            rulecovertchaos =           Has("Covert Chaos Unlock")
            ruleinsurancefraud =        Has("Insurance Fraud Unlock") &                     HasGroup("(Base Game) Plank/Cable Unlock", count=1)
            rulebluetidecomputers =     Has("The BlueTide Computers Unlock") &              HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Destruction Tools", count=1)
            rulespeeddeal =             Has("The Speed Deal Unlock") &                     (HasGroup("(Base Game) Wall Opening Tools", count=1) |   HasGroup("(Base Game) Destruction Tools", count=1))
            rulewetaffair =             Has("A Wet Affair Unlock") &                        HasGroup("(Base Game) Door Breaking Tools", count=1) &  HasGroup("(Base Game) Wall Opening Tools", count=1)
            rulepoweroutage =           Has("Power Outage Unlock") &                        HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Gun Tools", count=2)
            rulebasemotivational =      Has("(Base Game) Motivational Reminder Unlock") &   HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Destruction Tools", count=1) &    HasGroup("(Base Game) Gun Tools", count=1)
            ruleassortmentofdishes =    Has("An Assortment Of Dishes Unlock") &             HasGroup("(Base Game) Door Breaking Tools", count=1) &  HasGroup("(Base Game) Wall Opening Tools", count=2) &   HasGroup("(Base Game) Destruction Tools", count=1)
            ruleflooding =              Has("Flooding Unlock") &                            HasGroup("(Base Game) Wall Opening Tools", count=1) &   Has("(Base Game) Plank Unlock") &                       Has("Plank Max Length Upgrade", count=1) &      Has("Plank Amount Upgrade", count=1)
            rulechase =                 Has("The Chase Unlock")
            ruleroborazzi =             Has("Roborazzi Unlock")
            rulesecretingredients =     Has("The Secret Ingredients Unlock") &              HasGroup("(Base Game) Door Breaking Tools", count=1) &  HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Destruction Tools", count=2)
            rulebluetideshortage =      Has("The BlueTide Shortage Unlock") &               HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Plank/Cable Unlock", count=1)
            ruleshippinglogs =          Has("The Shipping Logs Unlock") &                   HasGroup("(Base Game) Wall Opening Tools", count=2)

            rulealarmsystem =           Has("The Alarm System Unlock") &       (Has("(Base Game) Sledge Hammer Unlock") | HasGroup("(Base Game) Destruction Tools", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Door Breaking Tools", count=1))
            rulemovingthegoods =        Has("Moving The Goods Unlock") &       (Has("(Base Game) Sledge Hammer Unlock") | HasGroup("(Base Game) Destruction Tools", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Door Breaking Tools", count=1))
            rulehavocinparaside =       Has("Havoc In Paradise Unlock") &      (Has("(Base Game) Sledge Hammer Unlock") | HasGroup("(Base Game) Destruction Tools", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Door Breaking Tools", count=1))
            ruleelenasrevenge =         Has("Elena's Revenge Unlock") &        (Has("(Base Game) Sledge Hammer Unlock") | HasGroup("(Base Game) Destruction Tools", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Door Breaking Tools", count=1))

            ruletruckloadoftrouble =    Has("Truckload Of Trouble Unlock") &              ((Has("(Base Game) Plank Unlock") &                       Has("Plank Amount Upgrade", count=2) &                  Has("Plank Max Length Upgrade", count=1)) |    (Has("(Base Game) Cable Unlock") &       Has("Cable Amount Upgrade", count=2) &  Has("Cable Stretch Upgrade", count=1)))
            ruleornamentordeal =        Has("Ornament Ordeal Unlock") &                     HasGroup("(Base Game) Wall Opening Tools", count=3) &   HasGroup("(Base Game) Gun Tools", count=1)
            rulequileztools =           Has("The Quilez Tools Unlock") &                    HasGroup("(Base Game) Wall Opening Tools", count=2) &   HasGroup("(Base Game) Destruction Tools", count=1)&     Has("(Base Game) Plank Unlock")&                Has("Plank Amount Upgrade", count=2)&   Has("(Base Game) BlueTide Unlock")&     Has("BlueTide Bottles Upgrade")
            ruleconnectingthedots =     Has("Connecting The Dots Unlock") &                 HasGroup("(Base Game) Wall Opening Tools", count=2) &   HasGroup("(Base Game) Destruction Tools", count=3)
            rulepawnshop =              Has("The Pawn Shop Unlock") &                       HasGroup("(Base Game) Wall Opening Tools", count=2) &   Has("(Base Game) Plank Unlock")
            ruledroidabduction =        Has("The Droid Abduction Unlock") &                 HasGroup("(Base Game) Wall Opening Tools", count=2) &   HasGroup("(Base Game) Destruction Tools", count=2)
            rulemaliceinwoonderland =   Has("Malice In Woonderland Unlock") &               HasGroup("(Base Game) Destruction Tools", count=3) &    HasGroup("(Base Game) Gun Tools", count=1) &            Has("(Base Game) Nitroglycerin Unlock")&        Has("Nitroglycerin Rounds Upgrade", count=2)
            rulehandlewithcare =        Has("Handle With Care Unlock") &                    HasGroup("(Base Game) Wall Opening Tools", count=2) &   HasGroup("(Base Game) Destruction Tools", count=1) &    Has ("(Base Game) Rocket Launcher Unlock") &    Has ("Rocket Launcher Rounds Upgrade", count=2)
            ruledroiddismount =         Has("Droid Dismount Unlock") &                      Has("(Base Game) Shotgun Unlock") &                     Has ("(Base Game) Rocket Launcher Unlock") &            Has ("Rocket Launcher Rounds Upgrade", count=2)
            rulefinaldiversion =        Has("The Final Diversion Unlock") &                 HasGroup("(Base Game) Destruction Tools", count=4)


        else:
            ruleoldbuildingproblem =    Has("Old Building Problem Unlock")
            ruleleecomputers =          Has("Lee Computers Unlock")
            rulelogindevices =          Has("Login Devices Unlock")
            rulemakingspace =           Has("Making Space Unlock")
            ruleclassiccars =           Has("Classic Cars Unlock")
            rulegpsdevices =            Has("The GPS Devices Unlock")
            rulecarwash =               Has("The Car Wash Unlock")
            ruleheavylifting =          Has("Heavy Lifting Unlock") &                       HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Plank/Cable Unlock", count=1)
            ruletower =                 Has("The Tower Unlock")
            rulefinearts =              Has("Fine Arts Unlock")
            ruletoolup =                Has("Tool Up Unlock") &                            (HasGroup("(Base Game) Wall Opening Tools", count=1) |   HasGroup("(Base Game) Destruction Tools", count=1)) &   HasGroup("(Base Game) Plank/Cable Unlock", count=1)
            ruleartreturn =             Has("Art Return Unlock") &                          Has("(Base Game) Extinguisher Unlock")
            rulecovertchaos =           Has("Covert Chaos Unlock")
            ruleinsurancefraud =        Has("Insurance Fraud Unlock") &                     HasGroup("(Base Game) Plank/Cable Unlock", count=1)
            rulebluetidecomputers =     Has("The BlueTide Computers Unlock") &              HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Destruction Tools", count=1)
            rulespeeddeal =             Has("The Speed Deal Unlock") &                     (HasGroup("(Base Game) Wall Opening Tools", count=1) |   HasGroup("(Base Game) Destruction Tools", count=1))
            rulewetaffair =             Has("A Wet Affair Unlock") &                        HasGroup("(Base Game) Door Breaking Tools", count=1) &  HasGroup("(Base Game) Wall Opening Tools", count=1)
            rulepoweroutage =           Has("Power Outage Unlock") &                        HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Gun Tools", count=2)
            rulebasemotivational =      Has("(Base Game) Motivational Reminder Unlock") &   HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Destruction Tools", count=1) &    HasGroup("(Base Game) Gun Tools", count=1)
            ruleassortmentofdishes =    Has("An Assortment Of Dishes Unlock") &             HasGroup("(Base Game) Door Breaking Tools", count=1) &  HasGroup("(Base Game) Wall Opening Tools", count=2) &   HasGroup("(Base Game) Destruction Tools", count=1)
            ruleflooding =              Has("Flooding Unlock") &                            HasGroup("(Base Game) Wall Opening Tools", count=1) &   Has("(Base Game) Plank Unlock")
            rulechase =                 Has("The Chase Unlock")
            ruleroborazzi =             Has("Roborazzi Unlock")
            rulesecretingredients =     Has("The Secret Ingredients Unlock") &              HasGroup("(Base Game) Door Breaking Tools", count=1) &  HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Destruction Tools", count=2)
            rulebluetideshortage =      Has("The BlueTide Shortage Unlock") &               HasGroup("(Base Game) Wall Opening Tools", count=1) &   HasGroup("(Base Game) Plank/Cable Unlock", count=1)
            ruleshippinglogs =          Has("The Shipping Logs Unlock") &                   HasGroup("(Base Game) Wall Opening Tools", count=2)

            rulealarmsystem =           Has("The Alarm System Unlock") &       (Has("(Base Game) Sledge Hammer Unlock") | HasGroup("(Base Game) Destruction Tools", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Door Breaking Tools", count=1))
            rulemovingthegoods =        Has("Moving The Goods Unlock") &       (Has("(Base Game) Sledge Hammer Unlock") | HasGroup("(Base Game) Destruction Tools", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Door Breaking Tools", count=1))
            rulehavocinparaside =       Has("Havoc In Paradise Unlock") &      (Has("(Base Game) Sledge Hammer Unlock") | HasGroup("(Base Game) Destruction Tools", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Door Breaking Tools", count=1))
            ruleelenasrevenge =         Has("Elena's Revenge Unlock") &        (Has("(Base Game) Sledge Hammer Unlock") | HasGroup("(Base Game) Destruction Tools", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Door Breaking Tools", count=1))

            ruletruckloadoftrouble =    Has("Truckload Of Trouble Unlock") &               (Has("(Base Game) Plank Unlock") |                       Has("Cable Unlock"))
            ruleornamentordeal =        Has("Ornament Ordeal Unlock") &                     HasGroup("(Base Game) Wall Opening Tools", count=3) &   HasGroup("(Base Game) Gun Tools", count=1)
            rulequileztools =           Has("The Quilez Tools Unlock") &                    HasGroup("(Base Game) Wall Opening Tools", count=2) &   HasGroup("(Base Game) Destruction Tools", count=2) &    Has("(Base Game) Plank Unlock") &       Has("(Base Game) BlueTide Unlock")
            ruleconnectingthedots =     Has("Connecting The Dots Unlock") &                 HasGroup("(Base Game) Wall Opening Tools", count=2) &   HasGroup("(Base Game) Destruction Tools", count=3)
            rulepawnshop =              Has("The Pawn Shop Unlock") &                       HasGroup("(Base Game) Wall Opening Tools", count=2) &   Has("(Base Game) Plank Unlock")
            ruledroidabduction =        Has("The Droid Abduction Unlock") &                 HasGroup("(Base Game) Wall Opening Tools",count=2) &    HasGroup("(Base Game) Destruction Tools", count=2)
            rulemaliceinwoonderland =   Has("Malice In Woonderland Unlock") &               HasGroup("(Base Game) Destruction Tools", count=3) &    HasGroup("(Base Game) Gun Tools", count=1) &            Has("(Base Game) Nitroglycerin Unlock")
            rulehandlewithcare =        Has("Handle With Care Unlock") &                    HasGroup("(Base Game) Wall Opening Tools",  count=2) &  HasGroup("(Base Game) Destruction Tools", count=1) &    Has("(Base Game) Rocket Launcher Unlock")
            ruledroiddismount =         Has("Droid Dismount Unlock") &                      Has("(Base Game) Shotgun Unlock") &                     Has("(Base Game) Rocket Launcher Unlock")
            rulefinaldiversion =        Has("The Final Diversion Unlock") &                 HasGroup("(Base Game) Destruction Tools", count=4)

        world.level_rules["Base Campaign"] = [
            ruleoldbuildingproblem,
            ruleleecomputers,
            ruleoldbuildingproblem,
            ruleleecomputers,
            rulelogindevices,
            rulemakingspace,
            ruleclassiccars,
            rulegpsdevices,
            rulecarwash,
            ruleheavylifting,
            ruletower,
            rulefinearts,
            ruletoolup,
            ruleartreturn,
            rulecovertchaos,
            ruleinsurancefraud,
            rulebluetidecomputers,
            rulespeeddeal,
            rulewetaffair,
            rulepoweroutage,
            rulebasemotivational,
            ruleassortmentofdishes,
            ruleflooding,
            rulechase,
            ruleroborazzi,
            rulesecretingredients,
            rulebluetideshortage,
            ruleshippinglogs,
            rulealarmsystem,
            rulemovingthegoods,
            rulehavocinparaside,
            ruleelenasrevenge,
            ruletruckloadoftrouble,
            ruleornamentordeal,
            rulequileztools,
            ruleconnectingthedots,
            rulepawnshop,
            ruledroidabduction,
            rulemaliceinwoonderland,
            rulehandlewithcare,
            ruledroiddismount,
            rulefinaldiversion,
        ]


        world.set_rule(menu_to_oldbuildingproblem, ruleoldbuildingproblem)
        world.set_rule(menu_to_leecomputers, ruleleecomputers)
        world.set_rule(menu_to_logindevices, rulelogindevices)
        world.set_rule(menu_to_makingspace, rulemakingspace)
        world.set_rule(menu_to_classiccars, ruleclassiccars)
        world.set_rule(menu_to_gpsdevices, rulegpsdevices)
        world.set_rule(menu_to_carwash, rulecarwash)
        world.set_rule(menu_to_heavylifting, ruleheavylifting)
        world.set_rule(menu_to_tower, ruletower)
        world.set_rule(menu_to_finearts, rulefinearts)
        world.set_rule(menu_to_toolup, ruletoolup)
        world.set_rule(menu_to_artreturn, ruleartreturn)
        world.set_rule(menu_to_covertchaos, rulecovertchaos)
        world.set_rule(menu_to_insurancefraud, ruleinsurancefraud)
        world.set_rule(menu_to_bluetidecomputers, rulebluetidecomputers)
        world.set_rule(menu_to_speeddeal, rulespeeddeal)
        world.set_rule(menu_to_wetaffair, rulewetaffair)
        world.set_rule(menu_to_poweroutage, rulepoweroutage)
        world.set_rule(menu_to_basemotivationalreminder, rulebasemotivational)
        world.set_rule(menu_to_assortmentofdishes, ruleassortmentofdishes)
        world.set_rule(menu_to_flooding, ruleflooding)
        world.set_rule(menu_to_chase, rulechase)
        world.set_rule(menu_to_roborazzi, ruleroborazzi)
        world.set_rule(menu_to_secretingredients, rulesecretingredients)
        world.set_rule(menu_to_bluetideshortage, rulebluetideshortage)
        world.set_rule(menu_to_shippinglogs, ruleshippinglogs)
        world.set_rule(menu_to_alarmsystem, rulealarmsystem)
        world.set_rule(menu_to_movingthegoods, rulemovingthegoods)
        world.set_rule(menu_to_havocinparaside, rulehavocinparaside)
        world.set_rule(menu_to_elenasrevenge, ruleelenasrevenge)
        world.set_rule(menu_to_truckloadoftrouble, ruletruckloadoftrouble)
        world.set_rule(menu_to_ornamentordeal, ruleornamentordeal)
        world.set_rule(menu_to_quileztools, rulequileztools)
        world.set_rule(menu_to_connectingthedots, ruleconnectingthedots)
        world.set_rule(menu_to_pawnshop, rulepawnshop)
        world.set_rule(menu_to_droidabduction, ruledroidabduction)
        world.set_rule(menu_to_maliceinwoonderland, rulemaliceinwoonderland)
        world.set_rule(menu_to_handlewithcare, rulehandlewithcare)
        world.set_rule(menu_to_droiddismount, ruledroiddismount)
        world.set_rule(menu_to_finaldiversion, rulefinaldiversion)

        if world.options.ValuableSanity:
            menu_to_leevaluable = world.get_entrance("Main Menu to Lee Valuables")
            leevaluable_to_leevaluablehard = world.get_entrance("Lee Valuables to Lee Valuables Harder")
            leevaluable_to_leevaluablecomputers = world.get_entrance("Lee Valuables to Lee Valuables Computers")
            menu_to_leevaluablewoonderland = world.get_entrance("Main Menu to Lee Valuables Woonderland")
    
            menu_to_marinavaluable = world.get_entrance("Main Menu to Marina Valuables")
            marinavaluable_to_marinavaluablehard = world.get_entrance("Marina Valuables to Marina Valuables Harder")
            marinavaluable_to_marinavaluablemakingspace = world.get_entrance("Marina Valuables to Marina Valuables Making Space")
            marinavaluable_to_marinavaluableafter = world.get_entrance("Marina Valuables to Marina Valuables After Art")
    
            menu_to_gordonvaluable = world.get_entrance("Main Menu to Gordon Valuables")
            gordonvaluable_to_gordonvaluablehard = world.get_entrance("Gordon Valuables to Gordon Valuables Harder")
            gordonvaluable_to_gordonvaluablefraud = world.get_entrance("Gordon Valuables to Gordon Valuables Fraud")
    
            menu_to_hollowrockvaluable = world.get_entrance("Main Menu to Hollowrock Valuables")
            hollowrockvaluable_to_hollowrockvaluablehard = world.get_entrance("Hollowrock Valuables to Hollowrock Valuables Harder")
            hollowrockvaluable_to_hollowrockvaluabledishes = world.get_entrance("Hollowrock Valuables to Hollowrock Valuables Dishes")
    
            menu_to_evertidesvaluable = world.get_entrance("Main Menu to Evertides Valuables")
            evertidesvaluable_to_evertidesvaluablehard = world.get_entrance("Evertides Valuables to Evertides Valuables Harder")
            evertidesvaluable_to_evertidesvaluablechaos = world.get_entrance("Evertides Valuables to Evertides Valuables Covert Chaos")
    
            menu_to_frustrumvaluable = world.get_entrance("Main Menu to Frustrum Valuables")
            frustrumvaluable_to_frustrumvaluablehard = world.get_entrance("Frustrum Valuables to Frustrum Valuables Harder")
            frustrumvaluable_to_frustrumvaluablechase = world.get_entrance("Frustrum Valuables to Frustrum Valuables Chase")
    
            menu_to_quilezvaluable = world.get_entrance("Main Menu to Quilez Valuables")
            quilezvaluable_to_quilezvaluablehard = world.get_entrance("Quilez Valuables to Quilez Valuables Harder")
            quilezvaluable_to_quilezvaluablecare = world.get_entrance("Quilez Valuables to Quilez Valuables Handle with Care")
    
            menu_to_islavaluable = world.get_entrance("Main Menu to Isla Valuables")
            islavaluable_to_islavaluablehard = world.get_entrance("Isla Valuables to Isla Valuables Harder")
    
            world.set_rule(menu_to_leevaluable, HasGroup("Lee Chemicals Unlock", count=1))
            world.set_rule(leevaluable_to_leevaluablehard, HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Destruction Tools", count=1))
            world.set_rule(leevaluable_to_leevaluablecomputers, Has("Lee Computers Unlock"))
            world.set_rule(menu_to_leevaluablewoonderland, Has("Malice In Woonderland Unlock") & HasGroup("(Base Game) Wall Opening Tools", count=1))
    
            world.set_rule(menu_to_marinavaluable, HasGroup("West Point Marina Unlock", count=1))
            world.set_rule(marinavaluable_to_marinavaluablehard, HasGroup("West Point Marina Unlock", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Destruction Tools", count=1))
            world.set_rule(marinavaluable_to_marinavaluablemakingspace, Has("Making Space Unlock"))
            world.set_rule(marinavaluable_to_marinavaluableafter, Has("Art Return Unlock") & HasGroup("(Base Game) Wall Opening Tools", count=1))
    
            world.set_rule(menu_to_gordonvaluable, HasGroup("Villa Gordon Unlock", count=1))
            world.set_rule(gordonvaluable_to_gordonvaluablehard, HasGroup("Villa Gordon Unlock", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Destruction Tools", count=1))
            world.set_rule(gordonvaluable_to_gordonvaluablefraud, Has("Insurance Fraud Unlock"))
    
            world.set_rule(menu_to_hollowrockvaluable, HasGroup("Hollowrock Island Unlock", count=1))
            world.set_rule(hollowrockvaluable_to_hollowrockvaluablehard, HasGroup("Hollowrock Island Unlock", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Destruction Tools", count=1))
            world.set_rule(hollowrockvaluable_to_hollowrockvaluabledishes, Has("An Assortment Of Dishes Unlock"))
    
            world.set_rule(menu_to_evertidesvaluable, HasGroup("Evertides Mall Unlock", count=1))
            world.set_rule(evertidesvaluable_to_evertidesvaluablehard, HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Destruction Tools", count=1))
            world.set_rule(evertidesvaluable_to_evertidesvaluablechaos, Has("Covert Chaos Unlock") & HasGroup("(Base Game) Wall Opening Tools", count=1))
    
            world.set_rule(menu_to_frustrumvaluable, HasGroup("Frustrum Unlock", count=1))
            world.set_rule(frustrumvaluable_to_frustrumvaluablehard, HasGroup("Frustrum Unlock", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Destruction Tools", count=1))
            world.set_rule(frustrumvaluable_to_frustrumvaluablechase, Has("The Chase Unlock") & HasGroup("(Base Game) Wall Opening Tools", count=1))
    
            world.set_rule(menu_to_quilezvaluable, HasGroup("Quilez Security Unlock", count=1))
            world.set_rule(quilezvaluable_to_quilezvaluablehard, HasGroup("Quilez Security Unlock", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Destruction Tools", count=1))
            world.set_rule(quilezvaluable_to_quilezvaluablecare, Has("Handle With Care Unlock"))
    
            world.set_rule(menu_to_islavaluable, HasGroup("Isla Estocastica Unlock", count=1))
            world.set_rule(islavaluable_to_islavaluablehard, HasGroup("Isla Estocastica Unlock", count=1) & HasGroup("(Base Game) Wall Opening Tools", count=1) & HasGroup("(Base Game) Destruction Tools", count=1))
    
        if world.options.ValuableSanity and world.options.ToolUpgrades:
    
            hollowrockvaluable_to_hollowrockvaluableevenharder = world.get_entrance("Hollowrock Valuables to Hollowrock Valuables Even Harder")
            world.set_rule(hollowrockvaluable_to_hollowrockvaluableevenharder, HasGroup("Hollowrock Island Unlock", count=1) & Has("(Base Game) Plank Unlock") & Has("Plank Amount Upgrade", count=3))
    
    
        if world.options.ValuableSanity and not world.options.ToolUpgrades:
    
            hollowrockvaluable_to_hollowrockvaluableevenharder = world.get_entrance("Hollowrock Valuables to Hollowrock Valuables Even Harder")
            world.set_rule(hollowrockvaluable_to_hollowrockvaluableevenharder, HasGroup("Hollowrock Island Unlock", count=1))


    if "Time Campers" in world.options.CampaignSelection:
        menu_to_stockingup = world.get_entrance("Main Menu to Stocking Up")
        menu_to_goingvolatile = world.get_entrance("Main Menu to Going Volatile")
        menu_to_hidingtraces = world.get_entrance("Main Menu to Hiding Traces")
        menu_to_preemptiveprohibition = world.get_entrance("Main Menu to Preemptive Prohibition")
        menu_to_tumblingaround = world.get_entrance("Main Menu to Tumbling Around")
        menu_to_greasinggears = world.get_entrance("Main Menu to Greasing the Gears")
        menu_to_timemotivationalreminder = world.get_entrance("Main Menu to (Time Campers) Motivational Reminder")
        menu_to_stolenhooves = world.get_entrance("Main Menu to Four Stolen Hooves")
        menu_to_chochoosingpath = world.get_entrance("Main Menu to Cho-Choosing Path")


        rulestockingup =        Has("Stocking Up Unlock") &                             HasGroup("(Time Campers) Heavy Destruction Tools", count=1) &   Has("(Time Campers) Plank Unlock")
        rulegoingvolatile =     Has("Going Volatile Unlock") &                          HasGroup("(Time Campers) Destruction Tools", count=2)
        rulehidingtraces =      Has("Hiding Traces Unlock") &                           HasGroup("(Time Campers) Gun Tools", count=2)
        rulepreemptive =        Has("Preemptive Prohibition Unlock") &                  HasGroup("(Time Campers) Heavy Destruction Tools", count=2)
        ruletumblingaround =    Has("Tumbling Around Unlock") &                         Has("(Time Campers) Plank Unlock")
        rulegreasinggears =     Has("Greasing the Gears Unlock") &                      HasGroup("(Time Campers) Destruction Tools", count=2) &         Has("(Time Campers) Plank Unlock")
        ruletimemotivational =  Has("(Time Campers) Motivational Reminder Unlock") &    HasGroup("(Time Campers) Gun Tools", count=2) &                 Has("(Time Campers) Gunpowder Barrel Unlock")
        rulefourstoolenhooves = Has("Four Stolen Hooves Unlock") &                      HasGroup("(Time Campers) Destruction Tools", count=1) &         Has("(Time Campers) Rope Unlock")
        rulechochoosingpath =   Has("Cho-Choosing Path Unlock") &                       HasGroup("(Time Campers) Destruction Tools", count=3) &         HasGroup("(Time Campers) Heavy Destruction Tools", count=4)

        world.level_rules["Time Campers"] = [

            rulestockingup,
            rulegoingvolatile,
            rulehidingtraces,
            rulepreemptive,
            ruletumblingaround,
            rulegreasinggears,
            ruletimemotivational,
            rulefourstoolenhooves,
            rulechochoosingpath,
        ]


        world.set_rule(menu_to_stockingup, rulestockingup)
        world.set_rule(menu_to_goingvolatile, rulegoingvolatile)
        world.set_rule(menu_to_hidingtraces, rulehidingtraces)
        world.set_rule(menu_to_preemptiveprohibition, rulepreemptive)
        world.set_rule(menu_to_tumblingaround, ruletumblingaround)
        world.set_rule(menu_to_greasinggears, rulegreasinggears)
        world.set_rule(menu_to_timemotivationalreminder, ruletimemotivational)
        world.set_rule(menu_to_stolenhooves, rulefourstoolenhooves)
        world.set_rule(menu_to_chochoosingpath, rulechochoosingpath)


        if world.options.TimeValuableSanity:
            timehub_to_timehubhard = world.get_entrance("Time Hub Valuables to Time Hub Valuables Hard")
            menu_to_combustown = world.get_entrance("Main Menu to Combustown Valuables")
            menu_to_mineralravine = world.get_entrance("Main Menu to Mineral Ravine Valuables")

            world.set_rule(timehub_to_timehubhard, Has("Greasing the Gears Unlock") | Has("(Time Campers) Motivational Reminder Unlock") | Has("Four Stolen Hooves Unlock") | Has("Cho-Choosing Path Unlock"))      # Come Back to This
            world.set_rule(menu_to_combustown, HasGroup("Combustown Unlock", count=1))
            world.set_rule(menu_to_mineralravine, HasGroup("Mineral Ravine Unlock", count=1))




def set_all_location_rules(world: TeardownWorld) -> None:

    if "Base Campaign" in world.options.CampaignSelection:
        if world.options.ToolUpgrades:
            if world.options.BundleTrack:
                world.set_rule(world.get_location("Blowtorch Fuel Upgrade 1"), Has("Cash", 100))
                world.set_rule(world.get_location("Blowtorch Fuel Upgrade 2"), Has("Cash", 200))
                world.set_rule(world.get_location("Blowtorch Fuel Upgrade 3"), Has("Cash", 300))
                world.set_rule(world.get_location("Blowtorch Fuel Upgrade 4"), Has("Cash", 400))

                world.set_rule(world.get_location("Shotgun Rounds Upgrade 1"), Has("Cash", 600))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 2"), Has("Cash", 800))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 3"), Has("Cash", 1000))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 4"), Has("Cash", 1200))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 5"), Has("Cash", 1400))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 6"), Has("Cash", 1600))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 7"), Has("Cash", 1800))

                world.set_rule(world.get_location("Shotgun Range Upgrade 1"), Has("Cash", 2100))
                world.set_rule(world.get_location("Shotgun Range Upgrade 2"), Has("Cash", 2400))

                world.set_rule(world.get_location("Shotgun Damage Upgrade 1"), Has("Cash", 2800))
                world.set_rule(world.get_location("Shotgun Damage Upgrade 2"), Has("Cash", 3200))

                world.set_rule(world.get_location("Plank Amount Upgrade 1"), Has("Cash", 3350))
                world.set_rule(world.get_location("Plank Amount Upgrade 2"), Has("Cash", 3500))
                world.set_rule(world.get_location("Plank Amount Upgrade 3"), Has("Cash", 3650))
                world.set_rule(world.get_location("Plank Amount Upgrade 4"), Has("Cash", 3800))
                world.set_rule(world.get_location("Plank Amount Upgrade 5"), Has("Cash", 3950))
                world.set_rule(world.get_location("Plank Amount Upgrade 6"), Has("Cash", 4100))
                world.set_rule(world.get_location("Plank Amount Upgrade 7"), Has("Cash", 4250))

                world.set_rule(world.get_location("Plank Width Upgrade 1"), Has("Cash", 4450))
                world.set_rule(world.get_location("Plank Width Upgrade 2"), Has("Cash", 4650))

                world.set_rule(world.get_location("Plank Max Length Upgrade 1"), Has("Cash", 4950))
                world.set_rule(world.get_location("Plank Max Length Upgrade 2"), Has("Cash", 5250))
                world.set_rule(world.get_location("Plank Max Length Upgrade 3"), Has("Cash", 5550))

                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 1"), Has("Cash", 5750))
                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 2"), Has("Cash", 5950))
                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 3"), Has("Cash", 6150))
                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 4"), Has("Cash", 6350))
                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 5"), Has("Cash", 6550))

                world.set_rule(world.get_location("Pipe Bomb Blast Upgrade 1"), Has("Cash", 7050))
                world.set_rule(world.get_location("Pipe Bomb Blast Upgrade 2"), Has("Cash", 7550))

                world.set_rule(world.get_location("Gun Rounds Upgrade 1"), Has("Cash", 7750))
                world.set_rule(world.get_location("Gun Rounds Upgrade 2"), Has("Cash", 7950))
                world.set_rule(world.get_location("Gun Rounds Upgrade 3"), Has("Cash", 8150))
                world.set_rule(world.get_location("Gun Rounds Upgrade 4"), Has("Cash", 8350))
                world.set_rule(world.get_location("Gun Rounds Upgrade 5"), Has("Cash", 8550))

                world.set_rule(world.get_location("Gun Range Upgrade 1"), Has("Cash", 8850))
                world.set_rule(world.get_location("Gun Range Upgrade 2"), Has("Cash", 9150))
                world.set_rule(world.get_location("Gun Range Upgrade 3"), Has("Cash", 9450))

                world.set_rule(world.get_location("Gun Damage Upgrade 1"), Has("Cash", 9750))
                world.set_rule(world.get_location("Gun Damage Upgrade 2"), Has("Cash", 10050))

                world.set_rule(world.get_location("Bomb Rounds Upgrade 1"), Has("Cash", 10450))
                world.set_rule(world.get_location("Bomb Rounds Upgrade 2"), Has("Cash", 10850))
                world.set_rule(world.get_location("Bomb Rounds Upgrade 3"), Has("Cash", 11250))
                world.set_rule(world.get_location("Bomb Rounds Upgrade 4"), Has("Cash", 11650))
                world.set_rule(world.get_location("Bomb Rounds Upgrade 5"), Has("Cash", 12050))

                world.set_rule(world.get_location("Bomb Blast Upgrade 1"), Has("Cash", 12550))
                world.set_rule(world.get_location("Bomb Blast Upgrade 2"), Has("Cash", 13050))

                world.set_rule(world.get_location("Rocket Launcher Rounds Upgrade 1"), Has("Cash", 13550))
                world.set_rule(world.get_location("Rocket Launcher Rounds Upgrade 2"), Has("Cash", 14050))
                world.set_rule(world.get_location("Rocket Launcher Rounds Upgrade 3"), Has("Cash", 14550))

                world.set_rule(world.get_location("Rocket Launcher Blast Upgrade 1"), Has("Cash", 15300))
                world.set_rule(world.get_location("Rocket Launcher Blast Upgrade 2"), Has("Cash", 16050))

                world.set_rule(world.get_location("Rocket Booster Rounds Upgrade 1"), Has("Cash", 16550))
                world.set_rule(world.get_location("Rocket Booster Rounds Upgrade 2"), Has("Cash", 17050))
                world.set_rule(world.get_location("Rocket Booster Rounds Upgrade 3"), Has("Cash", 17550))

                world.set_rule(world.get_location("Rocket Booster Power Upgrade 1"), Has("Cash", 18300))
                world.set_rule(world.get_location("Rocket Booster Power Upgrade 2"), Has("Cash", 19050))

                world.set_rule(world.get_location("Rocket Booster Time Upgrade 1"), Has("Cash", 19800))
                world.set_rule(world.get_location("Rocket Booster Time Upgrade 2"), Has("Cash", 20550))

                world.set_rule(world.get_location("Leaf Blower Power Upgrade 1"), Has("Cash", 20750))
                world.set_rule(world.get_location("Leaf Blower Power Upgrade 2"), Has("Cash", 20950))
                world.set_rule(world.get_location("Leaf Blower Power Upgrade 3"), Has("Cash", 21150))

                world.set_rule(world.get_location("Cable Amount Upgrade 1"), Has("Cash", 21450))
                world.set_rule(world.get_location("Cable Amount Upgrade 2"), Has("Cash", 21750))
                world.set_rule(world.get_location("Cable Amount Upgrade 3"), Has("Cash", 22050))

                world.set_rule(world.get_location("Cable Stretch Upgrade 1"), Has("Cash", 22450))
                world.set_rule(world.get_location("Cable Stretch Upgrade 2"), Has("Cash", 22850))

                world.set_rule(world.get_location("Vehicle Thruster Rounds Upgrade 1"), Has("Cash", 23350))
                world.set_rule(world.get_location("Vehicle Thruster Rounds Upgrade 2"), Has("Cash", 23850))
                world.set_rule(world.get_location("Vehicle Thruster Rounds Upgrade 3"), Has("Cash", 24350))

                world.set_rule(world.get_location("Vehicle Thruster Power Upgrade 1"), Has("Cash", 25100))
                world.set_rule(world.get_location("Vehicle Thruster Power Upgrade 2"), Has("Cash", 25850))

                world.set_rule(world.get_location("Nitroglycerin Rounds Upgrade 1"), Has("Cash", 26250))
                world.set_rule(world.get_location("Nitroglycerin Rounds Upgrade 2"), Has("Cash", 26650))
                world.set_rule(world.get_location("Nitroglycerin Rounds Upgrade 3"), Has("Cash", 27050))

                world.set_rule(world.get_location("Nitroglycerin Blast Upgrade 1"), Has("Cash", 27650))
                world.set_rule(world.get_location("Nitroglycerin Blast Upgrade 2"), Has("Cash", 28250))
                world.set_rule(world.get_location("Nitroglycerin Blast Upgrade 3"), Has("Cash", 28850))

                world.set_rule(world.get_location("Hunting Rifle Rounds Upgrade 1"), Has("Cash", 29250))
                world.set_rule(world.get_location("Hunting Rifle Rounds Upgrade 2"), Has("Cash", 29650))

                world.set_rule(world.get_location("BlueTide Bottles Upgrade 1"), Has("Cash", 30250))
                world.set_rule(world.get_location("BlueTide Bottles Upgrade 2"), Has("Cash", 30850))

                world.set_rule(world.get_location("BlueTide Duration Upgrade 1"), Has("Cash", 31650))
                world.set_rule(world.get_location("BlueTide Duration Upgrade 2"), Has("Cash", 32450))


            else:
                world.set_rule(world.get_location("Blowtorch Fuel Upgrade 1"), Has("Blowtorch Fuel Upgrade", count=1))
                world.set_rule(world.get_location("Blowtorch Fuel Upgrade 2"), Has("Blowtorch Fuel Upgrade", count=2))
                world.set_rule(world.get_location("Blowtorch Fuel Upgrade 3"), Has("Blowtorch Fuel Upgrade", count=3))
                world.set_rule(world.get_location("Blowtorch Fuel Upgrade 4"), Has("Blowtorch Fuel Upgrade", count=4))

                world.set_rule(world.get_location("Shotgun Rounds Upgrade 1"), Has("Shotgun Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 2"), Has("Shotgun Rounds Upgrade", count=2))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 3"), Has("Shotgun Rounds Upgrade", count=3))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 4"), Has("Shotgun Rounds Upgrade", count=4))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 5"), Has("Shotgun Rounds Upgrade", count=5))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 6"), Has("Shotgun Rounds Upgrade", count=6))
                world.set_rule(world.get_location("Shotgun Rounds Upgrade 7"), Has("Shotgun Rounds Upgrade", count=7))

                world.set_rule(world.get_location("Shotgun Range Upgrade 1"), Has("Shotgun Range Upgrade", count=1))
                world.set_rule(world.get_location("Shotgun Range Upgrade 2"), Has("Shotgun Range Upgrade", count=2))

                world.set_rule(world.get_location("Shotgun Damage Upgrade 1"), Has("Shotgun Damage Upgrade", count=1))
                world.set_rule(world.get_location("Shotgun Damage Upgrade 2"), Has("Shotgun Damage Upgrade", count=2))

                world.set_rule(world.get_location("Plank Amount Upgrade 1"), Has("Plank Amount Upgrade", count=1))
                world.set_rule(world.get_location("Plank Amount Upgrade 2"), Has("Plank Amount Upgrade", count=2))
                world.set_rule(world.get_location("Plank Amount Upgrade 3"), Has("Plank Amount Upgrade", count=3))
                world.set_rule(world.get_location("Plank Amount Upgrade 4"), Has("Plank Amount Upgrade", count=4))
                world.set_rule(world.get_location("Plank Amount Upgrade 5"), Has("Plank Amount Upgrade", count=5))
                world.set_rule(world.get_location("Plank Amount Upgrade 6"), Has("Plank Amount Upgrade", count=6))
                world.set_rule(world.get_location("Plank Amount Upgrade 7"), Has("Plank Amount Upgrade", count=7))

                world.set_rule(world.get_location("Plank Width Upgrade 1"), Has("Plank Width Upgrade", count=1))
                world.set_rule(world.get_location("Plank Width Upgrade 2"), Has("Plank Width Upgrade", count=2))

                world.set_rule(world.get_location("Plank Max Length Upgrade 1"), Has("Plank Max Length Upgrade", count=1))
                world.set_rule(world.get_location("Plank Max Length Upgrade 2"), Has("Plank Max Length Upgrade", count=2))
                world.set_rule(world.get_location("Plank Max Length Upgrade 3"), Has("Plank Max Length Upgrade", count=3))

                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 1"), Has("Pipe Bomb Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 2"), Has("Pipe Bomb Rounds Upgrade", count=2))
                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 3"), Has("Pipe Bomb Rounds Upgrade", count=3))
                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 4"), Has("Pipe Bomb Rounds Upgrade", count=4))
                world.set_rule(world.get_location("Pipe Bomb Rounds Upgrade 5"), Has("Pipe Bomb Rounds Upgrade", count=5))

                world.set_rule(world.get_location("Pipe Bomb Blast Upgrade 1"), Has("Pipe Bomb Blast Upgrade", count=1))
                world.set_rule(world.get_location("Pipe Bomb Blast Upgrade 2"), Has("Pipe Bomb Blast Upgrade", count=2))

                world.set_rule(world.get_location("Gun Rounds Upgrade 1"), Has("Gun Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Gun Rounds Upgrade 2"), Has("Gun Rounds Upgrade", count=2))
                world.set_rule(world.get_location("Gun Rounds Upgrade 3"), Has("Gun Rounds Upgrade", count=3))
                world.set_rule(world.get_location("Gun Rounds Upgrade 4"), Has("Gun Rounds Upgrade", count=4))
                world.set_rule(world.get_location("Gun Rounds Upgrade 5"), Has("Gun Rounds Upgrade", count=5))

                world.set_rule(world.get_location("Gun Range Upgrade 1"), Has("Gun Range Upgrade", count=1))
                world.set_rule(world.get_location("Gun Range Upgrade 2"), Has("Gun Range Upgrade", count=2))
                world.set_rule(world.get_location("Gun Range Upgrade 3"), Has("Gun Range Upgrade", count=3))

                world.set_rule(world.get_location("Gun Damage Upgrade 1"), Has("Gun Damage Upgrade", count=1))
                world.set_rule(world.get_location("Gun Damage Upgrade 2"), Has("Gun Damage Upgrade", count=2))

                world.set_rule(world.get_location("Bomb Rounds Upgrade 1"), Has("Bomb Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Bomb Rounds Upgrade 2"), Has("Bomb Rounds Upgrade", count=2))
                world.set_rule(world.get_location("Bomb Rounds Upgrade 3"), Has("Bomb Rounds Upgrade", count=3))
                world.set_rule(world.get_location("Bomb Rounds Upgrade 4"), Has("Bomb Rounds Upgrade", count=4))
                world.set_rule(world.get_location("Bomb Rounds Upgrade 5"), Has("Bomb Rounds Upgrade", count=5))

                world.set_rule(world.get_location("Bomb Blast Upgrade 1"), Has("Bomb Blast Upgrade", count=1))
                world.set_rule(world.get_location("Bomb Blast Upgrade 2"), Has("Bomb Blast Upgrade", count=2))

                world.set_rule(world.get_location("Rocket Launcher Rounds Upgrade 1"), Has("Rocket Launcher Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Rocket Launcher Rounds Upgrade 2"), Has("Rocket Launcher Rounds Upgrade", count=2))
                world.set_rule(world.get_location("Rocket Launcher Rounds Upgrade 3"), Has("Rocket Launcher Rounds Upgrade", count=3))

                world.set_rule(world.get_location("Rocket Launcher Blast Upgrade 1"), Has("Rocket Launcher Blast Upgrade", count=1))
                world.set_rule(world.get_location("Rocket Launcher Blast Upgrade 2"), Has("Rocket Launcher Blast Upgrade", count=2))

                world.set_rule(world.get_location("Rocket Booster Rounds Upgrade 1"), Has("Rocket Booster Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Rocket Booster Rounds Upgrade 2"), Has("Rocket Booster Rounds Upgrade", count=2))
                world.set_rule(world.get_location("Rocket Booster Rounds Upgrade 3"), Has("Rocket Booster Rounds Upgrade", count=3))

                world.set_rule(world.get_location("Rocket Booster Power Upgrade 1"), Has("Rocket Booster Power Upgrade", count=1))
                world.set_rule(world.get_location("Rocket Booster Power Upgrade 2"), Has("Rocket Booster Power Upgrade", count=2))

                world.set_rule(world.get_location("Rocket Booster Time Upgrade 1"), Has("Rocket Booster Time Upgrade", count=1))
                world.set_rule(world.get_location("Rocket Booster Time Upgrade 2"), Has("Rocket Booster Time Upgrade", count=2))

                world.set_rule(world.get_location("Leaf Blower Power Upgrade 1"), Has("Leaf Blower Power Upgrade", count=1))
                world.set_rule(world.get_location("Leaf Blower Power Upgrade 2"), Has("Leaf Blower Power Upgrade", count=2))
                world.set_rule(world.get_location("Leaf Blower Power Upgrade 3"), Has("Leaf Blower Power Upgrade", count=3))

                world.set_rule(world.get_location("Cable Amount Upgrade 1"), Has("Cable Amount Upgrade", count=1))
                world.set_rule(world.get_location("Cable Amount Upgrade 2"), Has("Cable Amount Upgrade", count=2))
                world.set_rule(world.get_location("Cable Amount Upgrade 3"), Has("Cable Amount Upgrade", count=3))

                world.set_rule(world.get_location("Cable Stretch Upgrade 1"), Has("Cable Stretch Upgrade", count=1))
                world.set_rule(world.get_location("Cable Stretch Upgrade 2"), Has("Cable Stretch Upgrade", count=2))

                world.set_rule(world.get_location("Vehicle Thruster Rounds Upgrade 1"), Has("Vehicle Thruster Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Vehicle Thruster Rounds Upgrade 2"), Has("Vehicle Thruster Rounds Upgrade", count=2))
                world.set_rule(world.get_location("Vehicle Thruster Rounds Upgrade 3"), Has("Vehicle Thruster Rounds Upgrade", count=3))

                world.set_rule(world.get_location("Vehicle Thruster Power Upgrade 1"), Has("Vehicle Thruster Power Upgrade", count=1))
                world.set_rule(world.get_location("Vehicle Thruster Power Upgrade 2"), Has("Vehicle Thruster Power Upgrade", count=2))

                world.set_rule(world.get_location("Nitroglycerin Rounds Upgrade 1"), Has("Nitroglycerin Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Nitroglycerin Rounds Upgrade 2"), Has("Nitroglycerin Rounds Upgrade", count=2))
                world.set_rule(world.get_location("Nitroglycerin Rounds Upgrade 3"), Has("Nitroglycerin Rounds Upgrade", count=3))

                world.set_rule(world.get_location("Nitroglycerin Blast Upgrade 1"), Has("Nitroglycerin Blast Upgrade", count=1))
                world.set_rule(world.get_location("Nitroglycerin Blast Upgrade 2"), Has("Nitroglycerin Blast Upgrade", count=2))
                world.set_rule(world.get_location("Nitroglycerin Blast Upgrade 3"), Has("Nitroglycerin Blast Upgrade", count=3))

                world.set_rule(world.get_location("Hunting Rifle Rounds Upgrade 1"), Has("Hunting Rifle Rounds Upgrade", count=1))
                world.set_rule(world.get_location("Hunting Rifle Rounds Upgrade 2"), Has("Hunting Rifle Rounds Upgrade", count=2))

                world.set_rule(world.get_location("BlueTide Bottles Upgrade 1"), Has("BlueTide Bottles Upgrade", count=1))
                world.set_rule(world.get_location("BlueTide Bottles Upgrade 2"), Has("BlueTide Bottles Upgrade", count=2))

                world.set_rule(world.get_location("BlueTide Duration Upgrade 1"), Has("BlueTide Duration Upgrade", count=1))
                world.set_rule(world.get_location("BlueTide Duration Upgrade 2"), Has("BlueTide Duration Upgrade", count=2))


def set_completion_condition(world: TeardownWorld) -> None:
    completion_rules = []

    if "Missions Goal" in world.options.GoalSelection:
        if world.options.FastGoal:
            completion_rules.append(HasGroup("All Levels", count=world.options.MissionAmount.value))

        else:
            required_count = world.options.MissionAmount.value
            all_rules = [rule for campaign_rules in world.level_rules.values() for rule in campaign_rules]
            completion_rules.append(AtLeast(required_count, *all_rules))

    if "Campaigns Goal" in world.options.GoalSelection:
        if world.options.FastGoal:
            goalamount = 0

            if "Base Campaign" in world.options.CampaignSelection:
                goalamount += 40

            if "Time Campers" in world.options.CampaignSelection:
                goalamount += 9

            completion_rules.append(HasGroup("All Levels", count=goalamount))

        else:
            for campaign, rules in world.level_rules.items():
                if campaign in world.options.CampaignSelection and rules:
                    completion_rules.append(AtLeast(len(rules), *rules))


    if "Items Goal" in world.options.GoalSelection:

        percent = world.options.ItemPercentage.value
        required_bananas = math.ceil(20 * (percent / 100))

        completion_rules.append(Has("Golden Banana", required_bananas))


    finalrule = And(*completion_rules) if completion_rules else True_()
    world.set_completion_rule(finalrule)








