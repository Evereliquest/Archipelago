from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import ScrapMechanicWorld

ITEM_NAME_TO_ID = {

    # Grow Labs
    # Always randomized if it's within the goal number
    "Grow Lab Key 1": 101,
    "Grow Lab Key 2": 102,
    "Grow Lab Key 3": 103,
    "Grow Lab Key 4": 104,
    "Grow Lab Key 5": 105,
    "Grow Lab Key 6": 106,
    "Grow Lab Key 7": 107,

    # Key Items
    # Tools with options, Whistle always
    "Sledge Hammer Unlock": 121,
    "Lift Unlock": 122,
    "New Best Friend Whistle": 171,

    # Bots
    # With option
    "Craftbot Unlock": 151,
    "Refinebot Unlock": 152,
    "Cookbot Unlock": 153,
    "Dressbot Unlock": 154,
    "Resource Collector Unlock": 155,

    "Crushbot Unlock": 171,
    "Prospectorbot Unlock": 171,
    "Sawbot Unlock": 171,

    "Schematic Bot Unlock": 171,

    # Plants
    # With option, otherwise vanilla (growlabs)
    "Cotton Seed Unlock": 171,
    "Pigment Flower Seed Unlock": 172,
    "Potato Seed Unlock": 173,
    "Tomato Seed Unlock": 174,
    "Carrot Seed Unlock": 175,
    "Redbeet Seed Unlock": 176,
    "Banana Seed Unlock": 177,
    "Chili Seed Unlock": 178,# What does unlock mean for this? Probably allow buying in either trader
    "Blueberry Seed Unlock": 179,
    "Orange Seed Unlock": 180,
    "Broccoli Seed Unlock": 181,
    "Pineapple Seed Unlock": 182,


    # Main Quests
    # Different for each, log book probably with option? (maybe condense it with hammer and lift into one?
    # Spud gun if sanity yes(so either main or spud sanity = yes)
    # All Else are 0= Fully vanilla, 1= randomized with no location replacement, 2= location replacement

    "Log Book Unlock": 171,  # Getting Started Check if theres actually a flag for this
    "Respawn Bed Schematic": 171,  # From A Strander In Need aka clear ruin
    "Saw Blade Schematic": 171,  # From A Strander In Need aka clear ruin
    # Wait for first supply quest
    "Gas Container Schematic": 171, # From Home is where your couch is aka Build Watchtower
    "Spud Gun Schematic": 171, # From Home is where your couch is aka Build Watchtower
    "Fire Extinguisher Schematic": 171, # From Built To Last aka Rebuild Watchtower
    "Access Card 2": 171, # The Vault aka 10 Thousand points
    "Access Card 3": 171, # Deep Pockets aka 100 Thousand points
    "Access Card 4": 171,  # Rock and Loaded aka 1 Million points


    # Supply Quests
    # Scrap gun if either spud of supply sanity enabled
    # All Else are 0= Fully vanilla, 1= randomized with no location replacement, 2= location replacement

    "Scrap Spud Gun Schematic": 123,
    "Piston Schematic": 171,
    "Drill Schematic": 171,
    "Fertilizer Schematic": 171,
    "Water Container Schematic": 171,
    "Water Cannon Schematic": 171,
    "Potato Ammo Container Schematic": 171,
    "Mountable Spud Gun Schematic": 171,
    "Cornade Schematic": 171,
    "Battery Schematic": 171,
    "Battery Container Schematic": 171,
    "Electric Engine Schematic": 171,
    "Alarm Clock Schematic": 171,
    "Hot Potato Schematic": 171,
    "Fire Launcher Schematic": 171,
    "Spaceship Floor Block Schematic": 171,
    "Spaceship Block Schematic": 171,
    "Growbed Schematic": 171,

    # Side Quests
    # On or Off
    "Bonsai Tree Schematic": 171,
    "Flytrap Plant Schematic": 171,
    "Green Totebot Statue Schematic": 171,
    "Blue Totebot Statue Schematic": 171,
    "Yellow Totebot Statue Schematic": 171,
    "Red Totebot Statue Schematic": 171,

    # Farmer Quests
    # On or Off
    "Table Lamp Schematic": 171,
    "Bowl Schematic": 171,
    "Coffee Pot Schematic": 171,
    "Male Mechanic Statue Schematic": 171,
    "Female Mechanic Statue Schematic": 171,
    "Maintenance Ship Statue Schematic": 171,
    "Safe Schematic": 171,
    "Bowling Ball Schematic": 171,
    "Ivy Pipe Straight Schematic": 171,
    "Ivy Pipe Bend Schematic": 171,
    "Ivy Pipe T Schematic": 171,
    "Lattice Panel Schematic": 171,
    "Door Handle Schematic": 171,
    "Modular Sofa Schematic": 171,
    "Modular Sofa Armrest Schematic": 171,
    "Lowrider Plaque Schematic": 171,
    "Wire Wheel Schematic": 171,
    "Wind Shield Schematic": 171,
    "Car Front Panel Schematic": 171,
    "Car Back Panel Schematic": 171,
    "Car Bumper Schematic": 171,
    "Back Mirror Schematic": 171,
    "Side Mirror Schematic": 171,
    "Synth Schematic": 171,
    "Computer Schematic": 171,
    "Fountain Schematic": 171,
    "Gas Stove Schematic": 171,
    "Kitchen Pot Schematic": 171,
    "Woc Picture Schematic": 171,

    # Scrapper Quests
    # On or Off
    "Farmbot Statue Schematic": 171,
    "Gold Platinum Bearing Schematic": 171,
    "Lava Lamp Schematic": 171,
    "Anvil Schematic": 171,
    "Beach Ball Schematic": 171,
    "Bottle Garden Schematic": 171,

    # Grow Lab Rewards
    # Always Randomize, Add location to what goal is
    "Large Chest Schematic": 171,  # First Grow Lab
    "Beehive Schematic": 171,  # Second Grow Lab
    "Freezer Schematic": 171,  # Third Grow Lab
    "Spud Shotgun Schematic": 171,  # Fourth Grow Lab
    "Thruster Schematic": 171,  # Fifth Grow Lab
    "XXL Chest Schematic": 171,  # Sixth Grow Lab
    "Fireworks Schematic": 171,  # Seventh Grow Lab

    # Extra Rewards for Grow Labs
    # Always Randomize, Add Locations for enough rewards to goal
    "Net Block Schematic": 171,  # First Reward
    "Punched Steel Blocks Schematic": 171,  # First Reward

    "Glass Tile Block Schematic": 171,  # Second Reward
    "Barrier Block Schematic": 171,  # Second Reward

    "Plastic Block Schematic": 171,  # Third Reward
    "Bubble Plastic Block Schematic": 171,  # Third Reward

    "Tile Block Schematic": 171,  # Fourth Reward
    "Brick Block Schematic": 171,  # Fourth Reward
    "Restroom Block Schematic": 171,  # Fourth Reward

    "Concrete Slab Block Schematic": 171,  # Fifth Reward
    "Striped Net Block Schematic": 171,  # Fifth Reward
    "Square Mesh Block Schematic": 171,  # Fifth Reward

    "Diamond Plate Block Schematic": 171,  # Sixth Reward
    "Extruded Metal Block Schematic": 171,  # Sixth Reward
    "Aluminum Block Schematic": 171,  # Sixth Reward

    "Cracked Concrete Block Schematic": 171,  # Seventh Reward
    "Worn Metal Block Schematic": 171,  # Seventh Reward
    "Rusted Metal Block Schematic": 171,  # Seventh Reward
    "Plaster Block Schematic": 171,  # Seventh Reward
    "Painted Wall Block Schematic": 171,  # Seventh Reward
    "Insulation Block Schematic": 171,  # Seventh Reward

    # Trader
    # Probably leave outfits alone, as well as "bundles" like sunshake and soil bag
    # Schematics can be randomized with 0 1 and 2, to either be vanilla, random, or random with locations
    "Timer Schematic": 171,
    "Sensor Schematic": 171,
    "Logic Gate Schematic": 171,
    "Ladder Schematic": 171,
    "Driver's Saddle Seat Schematic": 171,
    "Saddle Seat Schematic": 171,
    "Sport Suspension With Bearing Schematic": 171,
    "Off-Road Suspension With Bearing Schematic": 171,
    "Carpet Block Schematic": 171,
    "Path Light Block Schematic": 171,
    "Armored Glass Block Schematic": 171,
    "Concrete Big Foundation Schematic": 171,
    "Concrete Small Foundation Schematic": 171,
    "Concrete Pillar Schematic": 171,
    "Concrete Big Barrier Schematic": 171,
    "Concrete Small Barrier Schematic": 171,
    "Farmer Hat Outfit": 171,
    "Farmer Pants Outfit": 171,
    "Farmer Shoes Outfit": 171,
    "Farmer Backpack Outfit": 171,


    # Mining Hub Trading
    # Depends on option like other choice ones
    # If Enabled, randomize seed unlock, turret, wheel, other schematics,
    # leave outfit and other parts so not locations, create them if you wish
    "Plasma Drill Schematic": 171,  # From Trashbot Defeat Finish Making item

    "Turret Seat Schematic": 171,
    "Sticky Wheel Schematic": 171,
    "Chemical Container Schematic": 171,
    "Clay Schematic": 171,
    "Glowstick Schematic": 171,
    "Circuit Board Schematic": 171,
    "Small Explosive Canister Schematic": 171,
    "Large Explosive Canister Schematic": 171,
    "Spudling Gun Schematic": 171,
    "Clay Gun Schematic": 171,
    "Mountable Glow Gun Schematic": 171,
    "Sunshake Schematic": 171,
    "Range Light Schematic": 171,
    "Range Light Large Schematic": 171,
    "Fancy Bed Schematic": 171,
    "Tier 3 Wood Block Schematic": 171,
    "Tier 3 Concrete Block Schematic": 171,
    "Tier 3 Metal Block Schematic": 171,
    "Fancy Carpet Block Schematic": 171,
    "Scrap Canister Frame Schematic": 171,
    "Scrap Barrier Schematic": 171,
    "Scrap Beam Schematic": 171,
    "Scrap Stair Schematic": 171,
    "Scrap Cube Schematic": 171,
    "Monster Wheel Schematic": 171,
    "Monster Wheel Big Schematic": 171,

    "Miner Helmet Outfit": 171,
    "Miner Jacket Outfit": 171,
    "Miner Gloves Outfit": 171,
    "Miner Pants Outfit": 171,
    "Miner Shoes Outfit": 171,
    "Miner Backpack Outfit": 171,
    "Dekotora Hat Outfit": 171,
    "Dekotora Jacket Outfit": 171,
    "Dekotora Gloves Outfit": 171,
    "Dekotora Pants Outfit": 171,
    "Dekotora Shoes Outfit": 171,
    "Dekotora Backpack Outfit": 171,
    "Boombox": 171,
    "Dekotora Block": 171,
    "Dekotora Centerpiece Sign": 171,
    "Dekotora LED Horn": 171,
    "Dekotora Wheel": 171,
    "Dekotora Big Wheel": 171,
    "Dekotora Bearing Hubcap": 171,
    "Dekotora Star Hubcap": 171,
    "Dekotora Large Arrow Frame": 171,
    "Dekotora Truck Fender": 171,
    "Dekotora Side Light": 171,
    "Dekotora Headlight": 171,
    "Dekotora Top Light Panel": 171,
    "Dekotora Side Light Panel": 171,
    "Dekotora Wave Railing": 171,
    "Dekotora Star Headlight": 171,
    "Dekotora Side Panel": 171,
    "Dekotora Scrolling Star Sign": 171,
    "Dekotora Dot Array Panel": 171,
    "Dekotora Exhaust Panel": 171,
    "Dekotora Beam": 171,
    "Dekotora Pyramid": 171,
    "Dekotora Cube": 171,
    "Dekotora Rounded Light Panel": 171,
    "Dekotora Arror Frame": 171,
    "Dekotora Light Floor Panel": 171,
    "Dekotora Spinning Pole Light": 171,
    "Dekotora Stripe Light Ending": 171,
    "Dekotora Stripe Light Straight": 171,
    "Dekotora Stripe Light Bend": 171,
    "Dekotora Stripe Light Inward Bend": 171,
    "Dekotora Stripe Light Rounded Ending": 171,
    "Dekotora Diamond Floor Panel": 171,
    "Dekotora Scrolling Bearings": 171,
    "Dekotora Star": 171,
    "Dekotora Pill Light Panel": 171,
    "Dekotora Railing Extension": 171,
    "Dekotora Quarter Circle Railing": 171,
    "Dekotora Bulb Framing Straight": 171,
    "Dekotora Bulb Framing Intersection": 171,
    "Dekotora Bulb Framing Bend": 171,
    "Dekotora Bulb Framing Inward Bend": 171,

    # Initial Schematics
    # Always create 9 below (or do it game side, idc)
    "Scrap Gas Engine Schematic": 1,
    "Scrap Driver's Seat Schematic": 2,
    "Scrap Seat Schematic": 3,
    "Scrap Wheel Schematic": 4,
    "Bearing Schematic": 5,
    "Connect Tool Schematic": 6,
    "Switch Schematic": 7,
    "Gasoline Schematic": 8,
    "Portable Craftbot Schematic": 9,

    # These get created with Initial Schematics enabled
    "Paint Tool Schematic": 16,
    "Weld Tool Schematic": 17,
    "Cardboard Block Schematic": 18,
    "Wood Block Level 1 Schematic": 19,
    "Wood Block Level 2 Schematic": 20,
    "Metal Block Level 1 Schematic": 21,
    "Metal Block Level 2 Schematic": 22,
    "Sand Block Schematic": 23,
    "Concrete Block Level 1 Schematic": 24,
    "Concrete Block Level 2 Schematic": 25,
    "Glass Block Schematic": 26,
    "Button Schematic": 27,
    "Sport Suspension Schematic": 28,
    "Off-Road Suspension Schematic": 29,
    "Gas Engine Schematic": 30,
    "Driver's Seat Schematic": 31,
    "Seat Schematic": 32,
    "Controller Schematic": 33,
    "Small Digital Sign Schematic": 34,
    "Medium Digital Sign Schematic": 35,
    "Large Digital Sign Schematic": 36,
    "Radio Schematic": 37,
    "Horn Schematic": 38,
    "Scrap Chest Schematic": 39,
    "Small Chest Schematic": 40,
    "Vacuum Pump Schematic": 41,
    "Vacuum Pipe Schematic": 42,
    "Vacuum Pipe Corner Schematic": 43,
    "Vacuum Pipe T Schematic": 44,
    "Water Bucket Schematic": 45,
    "Soil Bag Schematic": 46,
    "Water Schematic": 47,
    "Chemical Schematic": 48,
    "Crude Oil Schematic": 49,
    "Glue Schematic": 51,
    "Paint Ammo Schematic": 52,
    "Ember Schematic": 53,
    "Wheel Schematic": 54,
    "Big Wheel Schematic": 55,
    "Beacon Schematic": 56,
    "Headlight Schematic": 58,
    "Solid Net Block Schematic": 59,
    "Small Pipe Short Schematic": 60,
    "Small Pipe Long Schematic": 61,
    "Small Pipe Bend Schematic": 62,
    "Small Pipe Tee Schematic": 63,
    "Small Pipe Corner Schematic": 64,
    "Small Pipe Four Way Schematic": 65,
    "Small Pipe Four Way Tee Schematic": 66,
    "Small Pipe Five Way Schematic": 67,
    "Small Pipe Six Way Schematic": 68,
    "Large Windshield Schematic": 69,
    "Small Windshield Schematic": 70,

    # Schematic Boxes
    # Seperate this into a range of settings, os they can choose intensity
    # All are currently created with the setting
    "Steel Pallet Schematic": 171,
    "Duct Long Schematic": 171,
    "Industrial Beam Four Way Schematic": 171,
    "Small Narrow Warehouse Ramp Schematic": 171,
    "Valve Schematic": 171,
    "Wires Long Schematic": 171,
    "Stop Sign Schematic": 171,
    "Giant Pipe Glass Long Schematic": 171,
    "Pipe Long Schematic": 171,
    "Berry BillBoard Schematic": 171,
    "Large Pipe Join Schematic": 171,
    "Scaffold Frame Schematic": 171,
    "Ventilation Grid Schematic": 171,
    "Water Dispenser Schematic": 171,
    "Shack Roof Schematic": 171,
    #"Concrete Small Barrier Schematic": 171, In Trader
    "Mop Set Schematic": 171,
    "Carpet Roll Schematic": 171,
    "Window Schematic": 171,
    "Warehouse Sink Schematic": 171,
    "Encryptor Holder Schematic": 171,
    "Broken Concrete Large Schematic": 171,
    "Open Plant Container Schematic": 171,
    "Warehouse Crate Schematic": 171,
    "Stand Support Center Schematic": 171,
    "Window With Curtains Schematic": 171,
    "Air Conditioner Schematic": 171,
    "Grass Container Schematic": 171,
    "Beware Farmbots Sign Schematic": 171,
    "Large Support Structure Schematic": 171,
    "Totebot Head: Bass, Schematic": 171,
    "Warehouse Wide Spotlight Schematic": 171,
    "Giant Pipe Glass Corner Schematic": 171,
    "Large Pipe Corner Schematic": 171,
    "Frame Beam Corner Schematic": 171,
    "Banana Box Schematic": 171,
    "Ship Blinds Schematic": 171,
    "Office Table A Schematic": 171,
    "Exit Sign Schematic": 171,
    "Generator Pipe Tee Schematic": 171,
    "Hollow Concrete Schematic": 171,
    "Totebot Head: Blip, Schematic": 171,
    "Satellite Dish Schematic": 171,
    "Stand Support Schematic": 171,
    "Packing Lamp Schematic": 171,
    "I-Beam Holder Schematic": 171,
    "Staircase Baluster Schematic": 171,
    "Traffic Cone Schematic": 171,
    "Office Chair Base Schematic": 171,
    #"Scrap Cube Schematic": 171, In Mining hub trader
    "Warehouse Ventilation Mount":171,
    "Large Taperoll Schematic": 171,
    "Hard Work Sign Schematic": 171,
    "Man Sign Schematic": 171,
    "Net Fence Schematic": 171,
    "Sale Sign Schematic": 171,
    "Herbs Pot Schematic": 171,
    "Generator Coil Corner Schematic": 171,
    "Cup Holder Schematic": 171,
    "Haystack Schematic": 171,
    "Scaffold Pallet Ramp Schematic": 171,
    "Garmet Box: Rare, Schematic": 171, # This real?
    "Fresh Neon Sign Schematic": 171,
    #"Concrete Pillar Schematic": 171,  In Trader
    "Crane Loading Floor Schematic": 171,
    "Staircase Railing Join Schematic": 171,
    "Small Support Structure Schematic": 171,
    "Shack Wall Schematic": 171,
    "Tubes Long Schematic": 171,
    "Elevator Sign Schematic": 171,
    "Metal Storage Corner C Schematic": 171,
    "Warehouse Brick Lamp Schematic": 171,
    "Skull Sign Schematic": 171,
    "I-Beam Corner Schematic": 171,
    "Cash Register Schematic": 171,
    "Net Frame Schematic": 171,
    "Large Pipe Extension Schematic": 171,
    "Wires Bend Schematic": 171,
    "Executive Office Chair Foot Schematic": 171,
    "Support Structure Schematic": 171,
    "Trigger Frame Schematic": 171,
    "Corner Brace Schematic": 171,
    "Arrow Sign Schematic": 171,
    "Power Generator Side Schematic": 171,
    "Industrial Beam Corner Schematic": 171,
    "Encryptor Frame Beam Schematic": 171,
    "Small Warehouse Ramp Schematic": 171,
    "Encryptor Frame Top Schematic": 171,
    "Office Table Leg Schematic": 171,
    "Bathtub Schematic": 171,
    "Sink Schematic": 171,
    "Power Station Schematic": 171,
    "Large Pipe Compressor Schematic": 171,
    "Fan Blade Cap Schematic": 171,
    "Giant Pipe Corner Schematic": 171,
    "Industrial Beam Corner Bend Schematic": 171,
    "Refined Coralium Schematic": 171,# Really?
    "Sound Isolation Large Schematic": 171,
    "Metal Storage Support Schematic": 171,
    "Wood Freight Crate Schematic": 171,
    "Crane Leg Schematic": 171,
    "Support Pillar Stand Schematic": 171,
    "Warehouse Ventilation Long Schematic": 171,
    "Ship Light Schematic": 171,
    "Warehouse Sign Schematic": 171,
    "Office Table B Schematic": 171,
    "Large Pipe Cap Schematic": 171,
    "Bathroom Stall Door Schematic": 171,
    "Totebot Head: Percussion, Schematic": 171,
    "Long I-Beam Schematic": 171,
    "Office Chair Schematic": 171,
    "Sickle Down Billboard Schematic": 171,
    "Packing Table Schematic": 171,
    "Pipe Corner Schematic": 171,
    "Net Frame Hatch Schematic": 171,
    "Metal Storage Floor Schematic": 171,
    "Square Window Schematic": 171,
    "Large Pipe Long Schematic": 171,
    "Crane Top Schematic": 171,
    "U-Beam Schematic": 171,
    "Small Rectangular Window Schematic": 171,
    "Holder Support Leg Base Schematic": 171,
    "Sunshake Vending Machine Schematic": 171,
    "Calendar Schematic": 171,
    #"Scrap Beam Schematic": 171, In Mining hub trader
    "Generator A Schematic": 171,
    #"Scrap Canister Frame Schematic": 171, In Mining hub trader
    "Warehouse Square Light Schematic": 171,
    "Window With Blinds Schematic": 171,
    "Ship Shelf Schematic": 171,
    "Large Narrow Warehouser Ramp Schematic": 171,
    "Industrial Beam Short Schematic": 171,
    "Cement Mix Schematic": 171,
    "Staircase Ramp Schematic": 171,
    "Garment Box Common Schematic": 171,# I don't think so
    "Giant Pipe Schematic": 171,
    "Tubes Short Schematic": 171,
    "Rounded Frame Corner Schematic": 171,
    "Old Restroom Mirror Schematic": 171,
    "Large Pipe Mount Schematic": 171,
    "Metal Storage Ramp Schematic": 171,
    "Ship Ceiling Ventilation Schematic": 171,
    "Giant Pipe Holder Schematic": 171,
    "Generator Tank Schematic": 171,
    "Large Tank Schematic": 171,
    "Sound Isolation Small Schematic": 171,
    "Warehouse Spotlight Schematic": 171,
    "Fuse Box Schematic": 171,
    #"Scrap Stair Schematic": 171, In Mining hub trader
    "Table Support Schematic": 171,
    "Fan Base Schematic": 171,
    "Metal Column Schematic": 171,
    "Wood Stairs Schematic": 171,
    "Wires Short Schematic": 171,
    "Banner Holder Schematic": 171,
    "Duct Join Schematic": 171,
    "Concave Wedge Schematic": 171,
    "Steel Support Bracket Schematic": 171,
    "Holder Support Leg Schematic": 171,
    "Construction Zone Sign Schematic": 171,
    "Unfolded Grow Box Schematic": 171,
    "Wrapping Roll Schematic": 171,
    "Ventilation Frame Schematic": 171,
    "Hay Bale Schematic": 171,
    "Old Fruit Stand Schematic": 171,
    "Large Rectangular Window Schematic": 171,
    "Warehouse Ventilation Short Schematic": 171,
    "Office Sign Schematic": 171,
    "Big Pot Schematic": 171,
    "Generator C Schematic": 171,
    "Garmet Box Epic Schematic": 171,# Another probably not
    "Wood Cable Spool Schematic": 171,
    "Warehouse Fluorescent Light Schematic": 171,
    "Road Sign Base Schematic": 171,
    "Broken Clock Schematic": 171,
    "Blueberry Juice Cylinder Schematic": 171,
    "Beetroot Box Schematic": 171,
    "Large Warehouse Ramp Schematic": 171,
    "Generator Coil Segment Schematic": 171,
    "Vegetable Box Schematic": 171,
    "Baby Duck Statuette Schematic": 171,
    "Scaffold Plastic Wall Schematic": 171,
    "Frame Beam Short Schematic": 171,
    "Giant Pipe Tee Schematic": 171,
    "Staircase Short Railing Schematic": 171,
    "Small Taperolls Schematic": 171,
    "Generator Pipe Long Schematic": 171,
    "Refined Matrixium Schematic": 171,# Really?
    "Warehouse Spot Small Schematic": 171,
    "Staircase Long Railing Schematic": 171,
    "Generator Pipe Corner Schematic": 171,
    "Large Pipe Short Schematic": 171,
    "Oily Toilet Seat Schematic": 171,
    "Generator Pipe Short Schematic": 171,
    "Short I-Beam Schematic": 171,
    "Scaffold Plank Schematic": 171,
    "Utility Sign Schematic": 171,
    "Tubes Join Schematic": 171,
    "Small Potted Plant Schematic": 171,
    "Unfolded Banana Box Schematic": 171,
    "Farmer Target Schematic": 171,
    "Fruit Box Schematic": 171,
    #"Concrete Small Foundation Schematic": 171,  In Trader
    "Orange Box Schematic": 171,
    "Metal Window Schematic": 171,
    "Generator B Schematic": 171,
    "Wood Freight Shell Schematic": 171,
    "Shelf Support Schematic": 171,
    "Crane Panel Schematic": 171,
    "Tubes Corner Schematic": 171,
    "File Cabinet Schematic": 171,
    "Encryptor Base Schematic": 171,
    "Scaffold Ledger Schematic": 171,
    "Metal Storage Corner A Schematic": 171,
    "Crane Hook Schematic": 171,
    "Giant Pipe Bracer Schematic": 171,
    "Executive Office Chair Schematic": 171,
    "Caution Sign Schematic": 171,
    "Stand Support A Schematic": 171,
    "Duct Short Schematic": 171,
    "Warehouse Ventilation Corner Schematic": 171,
    "Mattress Schematic": 171,
    "Pipe Join Schematic": 171,
    "Carpet Spool Holder Schematic": 171,
    "Totebot Head: Synth, Schematic": 171,
    "Tomato Juice Cylinder Schematic": 171,
    "Refined Crystalium Schematic": 171,# Another Refined
    "Packing Table Holder Schematic": 171,
    "Storage Sign Schematic": 171,
    "Staircase Banister Schematic": 171,
    "Broken Microwave Schematic": 171,
    "Welcome Sign Schematic": 171,
    "Shack Awning Schematic": 171,
    "Danger Sign Schematic": 171,
    "Standard Box Schematic": 171,
    "Crane Wheel Schematic": 171,
    "Metal Storage Corner B Schematic": 171,
    #"Concrete Big Foundation Schematic": 171, In Trader
    "Base Extension Schematic": 171,
    "Tall Shelf Support Schematic": 171,
    "Shelf Schematic": 171,
    "Frame Beam Light Schematic": 171,
    "Encryptor Base Plate Schematic": 171,
    "Udder Decoration Schematic": 171,
    "Do Not Enter Sign Schematic": 171,
    "Satellite Reflector Disc Schematic": 171,
    "Toilet Paper Schematic": 171,
    "Packing Sign Schematic": 171,
    "Tower Pole Schematic": 171,
    #"Concrete Big Barrier Schematic": 171, In Trader
    "Potted Vine Plant Schematic": 171,
    #"Scrap Barrier Schematic": 171, In Mining hub trader
    "Warehouse Wall Light Schematic": 171,
    "Shack Light Schematic": 171,
    "Crane Hook Block Schematic": 171,
    "Metal Storage Handle Schematic": 171,
    "Water Tank Schematic": 171,
    "Scaffolding Step Schematic": 171,
    "Large Metal Storage Lamp Schematic": 171,
    "Paint Bucket Schematic": 171,
    "Crane Cable Roll Schematic": 171,
    "Small Steel Bracket Schematic": 171,
    "Staircase Wedge Schematic": 171,
    "Main Humidifier Schematic": 171,
    "Concrete Block Mould Schematic": 171,
    "Potted Blooming Cactus Schematic": 171,
    "Potted Blue Flower Schematic": 171,
    "Small Tank Schematic": 171,
    "Shelf Pillar Schematic": 171,
    "Handle Schematic": 171,
    "Generator E Schematic": 171,
    "Fan Blade Schematic": 171,
    "Generator Pipe Four Way Schematic": 171,
    "Wires Concave Bend Schematic": 171,
    "Banner Schematic": 171,
    "Onion Box Schematic": 171,
    "Industrial Beam End Schematic": 171,
    "Metal Support Schematic": 171,
    "Unfolded Onion Box Schematic": 171,
    "Mug Schematic": 171,
    "Metal Storage Beam Schematic": 171,
    "Nut Schematic": 171,
    "Screw Schematic": 171,
    "Mannequin Boot Schematic": 171,
    "Falling Objects Sign Schematic": 171,
    "Shack Half Wall Schematic": 171,
    "Mannequin Hand Schematic": 171,
    "Wooden Crate Schematic": 171,
    "Slippery Surface Sign Schematic": 171,
    "Kitchen Counter Schematic": 171,
    "Duct End Schematic": 171,
    "License Plate Schematic": 171,
    "Pipe Short Schematic": 171,
    "Traffic Sign Schematic": 171,
    "Staircase Landing Schematic": 171,
    "Maintenance Ship Door Schematic": 171,
    "Tower Pole Top Schematic": 171,
    "Open Sign Schematic": 171,
    "Paper Stack Schematic": 171,
    "Duct Holder Schematic": 171,
    "Toilet Schematic": 171,
    "Pillow Schematic": 171,
    "Potted Seed Plant Schematic": 171,
    "Barrier Stand Schematic": 171,
    "Broken Concrete Medium Schematic": 171,
    "Broken Concrete Small Schematic": 171,
    "Locker Schematic": 171,
    "Plant Container Schematic": 171,
    "Industrial Beam Long Schematic": 171,
    "Shack Shade Sails Schematic": 171,
    "Cubicle Wall Schematic": 171,
    "Plunger Schematic": 171,
    "Farmbot Target Schematic": 171,
    "Refined Lemonium Schematic": 171, # Huh, not sure from schematic box
    "Potted Cactus Schematic": 171,
    "Metallic Tube Straight Schematic": 171,
    "Produce Billboard Schematic": 171,
    "Refined Nimbolium Schematic": 171, # Huh, not sure from schematic box
    "Frame Beam End Schematic": 171,
    "Metallic Tube Bend Schematic": 171,
    "Crane Body Schematic": 171,
    "Pack Instructions Sign Schematic": 171,
    "Staircase Step Schematic": 171,
    "Warehouse Ventilation Tee Schematic": 171,
    "Frame Beam Long Schematic": 171,
    "Industrial Beam Crossing Schematic": 171,
    "Fridge Schematic": 171,
    "Metallic Tube Schematic": 171,
    "Medium Tank Schematic": 171,
    "Construction Pallet Schematic": 171,
    "Stacked Crates Schematic": 171,
    "Women Sign Schematic": 171,
    "Recycling Bin Schematic": 171,
    "Generator D Schematic": 171,
    "Potted Plant Schematic": 171,
    "Work Light Schematic": 171,
    "Stand Support Base Schematic": 171,
    "Generator Pipe Holder Schematic": 171,
    "Holder Support Bend Schematic": 171,
    "Reflector Antenna Schematic": 171,
    "Warehouse Ventilation Drum Schematic": 171,
    "Antenna Schematic": 171,
    "Cucumber Box Schematic": 171,
    "Stand Support Long Schematic": 171,
    "Support Pillar Schematic": 171,
    "I-Beam End Schematic": 171,
    "Wood Box Schematic": 171,
    "Wires Convex Bend Schematic": 171,
    "Duct Corner Schematic": 171,
    "Carrot Box Schematic": 171,



    "Extra Nothing": 1000,

}

DEFAULT_ITEM_CLASSIFICATIONS = {

    # Grow Labs
    "Grow Lab Key 1": ItemClassification.progression,
    "Grow Lab Key 2": ItemClassification.progression,
    "Grow Lab Key 3": ItemClassification.progression,
    "Grow Lab Key 4": ItemClassification.progression,
    "Grow Lab Key 5": ItemClassification.progression,
    "Grow Lab Key 6": ItemClassification.progression,
    "Grow Lab Key 7": ItemClassification.progression,

    # Key Items
    "Sledge Hammer Unlock": ItemClassification.progression| ItemClassification.useful,
    "Lift Unlock": ItemClassification.progression| ItemClassification.useful,
    "New Best Friend Whistle": ItemClassification.progression| ItemClassification.useful,

    # Bots
    "Craftbot Unlock": ItemClassification.progression | ItemClassification.useful,
    "Refinebot Unlock": ItemClassification.progression | ItemClassification.useful,
    "Cookbot Unlock": ItemClassification.useful,
    "Dressbot Unlock": ItemClassification.progression,
    "Resource Collector Unlock": ItemClassification.progression | ItemClassification.useful,

    "Crushbot Unlock": ItemClassification.progression | ItemClassification.useful,
    "Prospectorbot Unlock": ItemClassification.progression | ItemClassification.useful,
    "Sawbot Unlock": ItemClassification.useful,
    "Schematic Bot Unlock": ItemClassification.progression,

    # Plants
    "Cotton Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Pigment Flower Seed Unlock": ItemClassification.useful,
    "Potato Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Tomato Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Carrot Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Redbeet Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Banana Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Chili Seed Unlock": ItemClassification.useful,
    "Blueberry Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Orange Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Broccoli Seed Unlock": ItemClassification.progression | ItemClassification.useful,
    "Pineapple Seed Unlock": ItemClassification.progression | ItemClassification.useful,

    # Main Quests
    "Log Book": ItemClassification.progression | ItemClassification.useful,
    "Respawn Bed Schematic": ItemClassification.progression | ItemClassification.useful,
    "Saw Blade Schematic": ItemClassification.progression | ItemClassification.useful,
    "Gas Container Schematic": ItemClassification.progression | ItemClassification.useful,
    "Spud Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Fire Extinguisher Schematic": ItemClassification.progression | ItemClassification.useful,
    "Access Card 2": ItemClassification.progression,
    "Access Card 3": ItemClassification.progression,
    "Access Card 4": ItemClassification.progression,

    # Supply Quests
    "Scrap Spud Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Piston Schematic": ItemClassification.progression | ItemClassification.useful,
    "Drill Schematic": ItemClassification.progression | ItemClassification.useful,
    "Fertilizer Schematic": ItemClassification.useful,
    "Water Container Schematic": ItemClassification.progression | ItemClassification.useful,
    "Water Cannon Schematic": ItemClassification.progression | ItemClassification.useful,
    "Potato Ammo Container Schematic": ItemClassification.progression | ItemClassification.useful,
    "Mountable Spud Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Cornade Schematic": ItemClassification.progression | ItemClassification.useful,
    "Battery Schematic": ItemClassification.progression | ItemClassification.useful,
    "Battery Container Schematic": ItemClassification.progression | ItemClassification.useful,
    "Electric Engine Schematic": ItemClassification.progression | ItemClassification.useful,
    "Alarm Clock Schematic": ItemClassification.useful,
    "Hot Potato Schematic": ItemClassification.useful,
    "Fire Launcher Schematic": ItemClassification.useful,
    "Spaceship Floor Block Schematic": ItemClassification.useful,
    "Spaceship Block Schematic": ItemClassification.useful,
    "Growbed Schematic": ItemClassification.useful,

    # Side Quests
    "Bonsai Tree Schematic": ItemClassification.filler,
    "Flytrap Plant Schematic": ItemClassification.filler,
    "Green Totebot Statue Schematic": ItemClassification.filler,
    "Blue Totebot Statue Schematic": ItemClassification.filler,
    "Yellow Totebot Statue Schematic": ItemClassification.filler,
    "Red Totebot Statue Schematic": ItemClassification.filler,

    # Side Quests
    "Table Lamp Schematic": ItemClassification.filler,
    "Bowl Schematic": ItemClassification.filler,
    "Coffee Pot Schematic": ItemClassification.filler,
    "Male Mechanic Statue Schematic": ItemClassification.filler,
    "Female Mechanic Statue Schematic": ItemClassification.filler,
    "Maintenance Ship Statue Schematic": ItemClassification.filler,
    "Safe Schematic": ItemClassification.filler,
    "Bowling Ball Schematic": ItemClassification.filler,
    "Ivy Pipe Straight Schematic": ItemClassification.filler,
    "Ivy Pipe Bend Schematic": ItemClassification.filler,
    "Ivy Pipe T Schematic": ItemClassification.filler,
    "Lattice Panel Schematic": ItemClassification.filler,
    "Door Handle Schematic": ItemClassification.filler,
    "Modular Sofa Schematic": ItemClassification.filler,
    "Modular Sofa Armrest Schematic": ItemClassification.filler,
    "Lowrider Plaque Schematic": ItemClassification.filler,
    "Wire Wheel Schematic": ItemClassification.filler,
    "Wind Shield Schematic": ItemClassification.filler,
    "Car Front Panel Schematic": ItemClassification.filler,
    "Car Back Panel Schematic": ItemClassification.filler,
    "Car Bumper Schematic": ItemClassification.filler,
    "Back Mirror Schematic": ItemClassification.filler,
    "Side Mirror Schematic": ItemClassification.filler,
    "Synth Schematic": ItemClassification.filler,
    "Computer Schematic": ItemClassification.filler,
    "Fountain Schematic": ItemClassification.filler,
    "Gas Stove Schematic": ItemClassification.filler,
    "Kitchen Pot Schematic": ItemClassification.filler,
    "Woc Picture Schematic": ItemClassification.filler,

    # Scrapper Quests
    "Farmbot Statue Schematic": ItemClassification.filler,
    "Gold Platinum Bearing Schematic": ItemClassification.filler,
    "Lava Lamp Schematic": ItemClassification.filler,
    "Anvil Schematic": ItemClassification.filler,
    "Beach Ball Schematic": ItemClassification.filler,
    "Bottle Garden Schematic": ItemClassification.filler,

    # Grow Lab Rewards
    "Large Chest Schematic": ItemClassification.progression | ItemClassification.useful,
    "Beehive Schematic": ItemClassification.useful,
    "Freezer Schematic": ItemClassification.useful,
    "Spud Shotgun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Thruster Schematic": ItemClassification.progression | ItemClassification.useful,
    "XXL Chest Schematic": ItemClassification.progression | ItemClassification.useful,
    "Fireworks Schematic": ItemClassification.useful,

    # Extra Rewards for Grow Labs
    "Net Block Schematic": ItemClassification.useful,
    "Punched Steel Blocks": ItemClassification.useful,
    "Glass Tile Block Schematic": ItemClassification.useful,
    "Barrier Block Schematic": ItemClassification.useful,
    "Plastic Block Schematic": ItemClassification.useful,
    "Bubble Plastic Block Schematic": ItemClassification.useful,
    "Tile Block Schematic": ItemClassification.filler,
    "Brick Block Schematic": ItemClassification.useful,
    "Restroom Block Schematic": ItemClassification.filler,
    "Concrete Slab Block Schematic": ItemClassification.filler,
    "Striped Net Block Schematic": ItemClassification.filler,
    "Square Mesh Block Schematic": ItemClassification.filler,
    "Diamond Plate Block Schematic": ItemClassification.filler,
    "Extruded Metal Block Schematic": ItemClassification.filler,
    "Aluminum Block Schematic": ItemClassification.filler,
    "Cracked Concrete Block Schematic": ItemClassification.filler,
    "Worn Metal Block Schematic": ItemClassification.filler,
    "Rusted Metal Block Schematic": ItemClassification.filler,
    "Plaster Block Schematic": ItemClassification.filler,
    "Painted Wall Block Schematic": ItemClassification.filler,
    "Insulation Block Schematic": ItemClassification.filler,

    # Trader
    "Timer Schematic": ItemClassification.useful,
    "Sensor Schematic": ItemClassification.progression | ItemClassification.useful,
    "Logic Gate Schematic": ItemClassification.progression | ItemClassification.useful,
    "Ladder Schematic": ItemClassification.useful,
    "Driver's Saddle Seat Schematic": ItemClassification.progression | ItemClassification.useful,
    "Saddle Seat Schematic": ItemClassification.useful,
    "Sport Suspension With Bearing Schematic": ItemClassification.useful,
    "Off-Road Suspension With Bearing Schematic": ItemClassification.useful,
    "Carpet Block Schematic": ItemClassification.filler,
    "Path Light Block Schematic": ItemClassification.filler,
    "Armored Glass Block Schematic": ItemClassification.useful,
    "Concrete Big Foundation Schematic": ItemClassification.filler,
    "Concrete Small Foundation Schematic": ItemClassification.filler,
    "Concrete Pillar Schematic": ItemClassification.filler,
    "Concrete Big Barrier Schematic": ItemClassification.filler,
    "Concrete Small Barrier Schematic": ItemClassification.filler,

    # Mining
    "Plasma Drill Schematic": ItemClassification.progression | ItemClassification.useful,

    "Turret Seat Schematic": ItemClassification.progression | ItemClassification.useful,
    "Sticky Wheel Schematic": ItemClassification.progression | ItemClassification.useful,
    "Chemical Container Schematic": ItemClassification.progression | ItemClassification.useful,
    "Clay Schematic": ItemClassification.progression | ItemClassification.useful,
    "Glowstick Schematic": ItemClassification.progression | ItemClassification.useful,
    "Circuit Board Schematic": ItemClassification.progression | ItemClassification.useful,
    "Small Explosive Canister Schematic": ItemClassification.progression | ItemClassification.useful,
    "Large Explosive Canister Schematic": ItemClassification.progression | ItemClassification.useful,
    "Spudling Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Clay Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Mountable Glow Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Sunshake Schematic": ItemClassification.progression | ItemClassification.useful,
    "Range Light Schematic": ItemClassification.progression | ItemClassification.useful,
    "Range Light Large Schematic": ItemClassification.progression | ItemClassification.useful,
    "Fancy Bed Schematic": ItemClassification.progression | ItemClassification.useful,
    "Tier 3 Wood Block Schematic": ItemClassification.progression | ItemClassification.useful,
    "Tier 3 Concrete Block Schematic": ItemClassification.progression | ItemClassification.useful,
    "Tier 3 Metal Block Schematic": ItemClassification.progression | ItemClassification.useful,
    "Fancy Carpet Block Schematic": ItemClassification.progression | ItemClassification.useful,
    "Scrap Canister Frame Schematic": ItemClassification.progression | ItemClassification.useful,
    "Scrap Barrier Schematic": ItemClassification.progression | ItemClassification.useful,
    "Scrap Beam Schematic": ItemClassification.progression | ItemClassification.useful,
    "Scrap Stair Schematic": ItemClassification.progression | ItemClassification.useful,
    "Scrap Cube Schematic": ItemClassification.progression | ItemClassification.useful,
    "Monster Wheel Schematic": ItemClassification.progression | ItemClassification.useful,
    "Monster Wheel Big Schematic": ItemClassification.progression | ItemClassification.useful,

    # Initial Schematics
    "Scrap Gas Engine Schematic": ItemClassification.progression| ItemClassification.useful,
    "Scrap Driver's Seat Schematic": ItemClassification.progression| ItemClassification.useful,
    "Scrap Seat Schematic": ItemClassification.useful,
    "Scrap Wheel Schematic": ItemClassification.progression| ItemClassification.useful,
    "Bearing Schematic": ItemClassification.progression| ItemClassification.useful,
    "Connect Tool Schematic": ItemClassification.progression| ItemClassification.useful,
    "Switch Schematic": ItemClassification.progression| ItemClassification.useful,
    "Gasoline Schematic": ItemClassification.progression| ItemClassification.useful,
    "Portable Craftbot Schematic": ItemClassification.useful,

    "Paint Tool Schematic": ItemClassification.useful,
    "Weld Tool Schematic": ItemClassification.progression| ItemClassification.useful,
    "Cardboard Block Schematic": ItemClassification.useful,
    "Wood Block Level 1 Schematic": ItemClassification.progression,
    "Wood Block Level 2 Schematic": ItemClassification.useful,
    "Metal Block Level 1 Schematic": ItemClassification.progression,
    "Metal Block Level 2 Schematic": ItemClassification.progression,
    "Sand Block Schematic": ItemClassification.progression,
    "Concrete Block Level 1 Schematic": ItemClassification.progression,
    "Concrete Block Level 2 Schematic": ItemClassification.useful,
    "Glass Block Schematic": ItemClassification.progression,
    "Button Schematic": ItemClassification.progression| ItemClassification.useful,
    "Sport Suspension Schematic": ItemClassification.progression,
    "Off-Road Suspension Schematic": ItemClassification.progression,
    "Gas Engine Schematic": ItemClassification.progression| ItemClassification.useful,
    "Driver's Seat Schematic": ItemClassification.progression| ItemClassification.useful,
    "Seat Schematic": ItemClassification.useful,
    "Controller Schematic": ItemClassification.progression| ItemClassification.useful,
    "Small Digital Sign Schematic": ItemClassification.useful,
    "Medium Digital Sign Schematic": ItemClassification.useful,
    "Large Digital Sign Schematic": ItemClassification.useful,
    "Radio Schematic": ItemClassification.useful,
    "Horn Schematic": ItemClassification.useful,
    "Scrap Chest Schematic": ItemClassification.progression| ItemClassification.useful,
    "Small Chest Schematic": ItemClassification.progression| ItemClassification.useful,
    "Vacuum Pump Schematic": ItemClassification.progression| ItemClassification.useful,
    "Vacuum Pipe Schematic": ItemClassification.useful,
    "Vacuum Pipe Corner Schematic": ItemClassification.useful,
    "Vacuum Pipe T Schematic": ItemClassification.useful,
    "Water Bucket Schematic": ItemClassification.progression,
    "Soil Bag Schematic": ItemClassification.useful,
    "Water Schematic": ItemClassification.progression,
    "Chemical Schematic": ItemClassification.progression,
    "Crude Oil Schematic": ItemClassification.progression,
    "Glue Schematic": ItemClassification.progression,
    "Paint Ammo Schematic": ItemClassification.progression,
    "Ember Schematic": ItemClassification.useful,
    "Wheel Schematic": ItemClassification.progression| ItemClassification.useful,
    "Big Wheel Schematic": ItemClassification.progression| ItemClassification.useful,
    "Beacon Schematic": ItemClassification.useful,
    "Headlight Schematic": ItemClassification.useful,
    "Solid Net Block Schematic": ItemClassification.useful,
    "Small Pipe Short Schematic": ItemClassification.useful,
    "Small Pipe Long Schematic": ItemClassification.useful,
    "Small Pipe Bend Schematic": ItemClassification.useful,
    "Small Pipe Tee Schematic": ItemClassification.useful,
    "Small Pipe Corner Schematic": ItemClassification.useful,
    "Small Pipe Four Way Schematic": ItemClassification.useful,
    "Small Pipe Four Way Tee Schematic": ItemClassification.useful,
    "Small Pipe Five Way Schematic": ItemClassification.useful,
    "Small Pipe Six Way Schematic": ItemClassification.useful,
    "Large Windshield Schematic": ItemClassification.filler,
    "Small Windshield Schematic": ItemClassification.filler,

    # Schematic Boxes
    "Steel Pallet Schematic": ItemClassification.filler,
    "Duct Long Schematic": ItemClassification.filler,
    "Industrial Beam Four Way Schematic": ItemClassification.filler,
    "Small Narrow Warehouse Ramp Schematic": ItemClassification.filler,
    "Valve Schematic": ItemClassification.filler,
    "Wires Long Schematic": ItemClassification.filler,
    "Stop Sign Schematic": ItemClassification.filler,
    "Giant Pipe Glass Long Schematic": ItemClassification.filler,
    "Pipe Long Schematic": ItemClassification.filler,
    "Berry BillBoard Schematic": ItemClassification.filler,
    "Large Pipe Join Schematic": ItemClassification.filler,
    "Scaffold Frame Schematic": ItemClassification.filler,
    "Ventilation Grid Schematic": ItemClassification.filler,
    "Water Dispenser Schematic": ItemClassification.filler,
    "Shack Roof Schematic": ItemClassification.filler,
    "Mop Set Schematic": ItemClassification.filler,
    "Carpet Roll Schematic": ItemClassification.filler,
    "Window Schematic": ItemClassification.filler,
    "Warehouse Sink Schematic": ItemClassification.filler,
    "Encryptor Holder Schematic": ItemClassification.filler,
    "Broken Concrete Large Schematic": ItemClassification.filler,
    "Open Plant Container Schematic": ItemClassification.filler,
    "Warehouse Crate Schematic": ItemClassification.filler,
    "Stand Support Center Schematic": ItemClassification.filler,
    "Window With Curtains Schematic": ItemClassification.filler,
    "Air Conditioner Schematic": ItemClassification.filler,
    "Grass Container Schematic": ItemClassification.filler,
    "Beware Farmbots Sign Schematic": ItemClassification.filler,
    "Large Support Structure Schematic": ItemClassification.filler,
    "Totebot Head: Bass, Schematic": ItemClassification.filler,
    "Warehouse Wide Spotlight Schematic": ItemClassification.filler,
    "Giant Pipe Glass Corner Schematic": ItemClassification.filler,
    "Large Pipe Corner Schematic": ItemClassification.filler,
    "Frame Beam Corner Schematic": ItemClassification.filler,
    "Banana Box Schematic": ItemClassification.filler,
    "Ship Blinds Schematic": ItemClassification.filler,
    "Office Table A Schematic": ItemClassification.filler,
    "Exit Sign Schematic": ItemClassification.filler,
    "Generator Pipe Tee Schematic": ItemClassification.filler,
    "Hollow Concrete Schematic": ItemClassification.filler,
    "Totebot Head: Blip, Schematic": ItemClassification.filler,
    "Satellite Dish Schematic": ItemClassification.filler,
    "Stand Support Schematic": ItemClassification.filler,
    "Packing Lamp Schematic": ItemClassification.filler,
    "I-Beam Holder Schematic": ItemClassification.filler,
    "Staircase Baluster Schematic": ItemClassification.filler,
    "Traffic Cone Schematic": ItemClassification.filler,
    "Office Chair Base Schematic": ItemClassification.filler,
    "Warehouse Ventilation Mount": ItemClassification.filler,
    "Large Taperoll Schematic": ItemClassification.filler,
    "Hard Work Sign Schematic": ItemClassification.filler,
    "Man Sign Schematic": ItemClassification.filler,
    "Net Fence Schematic": ItemClassification.filler,
    "Sale Sign Schematic": ItemClassification.filler,
    "Herbs Pot Schematic": ItemClassification.filler,
    "Generator Coil Corner Schematic": ItemClassification.filler,
    "Cup Holder Schematic": ItemClassification.filler,
    "Haystack Schematic": ItemClassification.filler,
    "Scaffold Pallet Ramp Schematic": ItemClassification.filler,
    "Garmet Box: Rare, Schematic": ItemClassification.filler,
    "Fresh Neon Sign Schematic": ItemClassification.filler,
    "Crane Loading Floor Schematic": ItemClassification.filler,
    "Staircase Railing Join Schematic": ItemClassification.filler,
    "Small Support Structure Schematic": ItemClassification.filler,
    "Shack Wall Schematic": ItemClassification.filler,
    "Tubes Long Schematic": ItemClassification.filler,
    "Elevator Sign Schematic": ItemClassification.filler,
    "Metal Storage Corner C Schematic": ItemClassification.filler,
    "Warehouse Brick Lamp Schematic": ItemClassification.filler,
    "Skull Sign Schematic": ItemClassification.filler,
    "I-Beam Corner Schematic": ItemClassification.filler,
    "Cash Register Schematic": ItemClassification.filler,
    "Net Frame Schematic": ItemClassification.filler,
    "Large Pipe Extension Schematic": ItemClassification.filler,
    "Wires Bend Schematic": ItemClassification.filler,
    "Executive Office Chair Foot Schematic": ItemClassification.filler,
    "Support Structure Schematic": ItemClassification.filler,
    "Trigger Frame Schematic": ItemClassification.filler,
    "Corner Brace Schematic": ItemClassification.filler,
    "Arrow Sign Schematic": ItemClassification.filler,
    "Power Generator Side Schematic": ItemClassification.filler,
    "Industrial Beam Corner Schematic": ItemClassification.filler,
    "Encryptor Frame Beam Schematic": ItemClassification.filler,
    "Small Warehouse Ramp Schematic": ItemClassification.filler,
    "Encryptor Frame Top Schematic": ItemClassification.filler,
    "Office Table Leg Schematic": ItemClassification.filler,
    "Bathtub Schematic": ItemClassification.filler,
    "Sink Schematic": ItemClassification.filler,
    "Power Station Schematic": ItemClassification.filler,
    "Large Pipe Compressor Schematic": ItemClassification.filler,
    "Fan Blade Cap Schematic": ItemClassification.filler,
    "Giant Pipe Corner Schematic": ItemClassification.filler,
    "Industrial Beam Corner Bend Schematic": ItemClassification.filler,
    "Refined Coralium Schematic": ItemClassification.filler,
    "Sound Isolation Large Schematic": ItemClassification.filler,
    "Metal Storage Support Schematic": ItemClassification.filler,
    "Wood Freight Crate Schematic": ItemClassification.filler,
    "Crane Leg Schematic": ItemClassification.filler,
    "Support Pillar Stand Schematic": ItemClassification.filler,
    "Warehouse Ventilation Long Schematic": ItemClassification.filler,
    "Ship Light Schematic": ItemClassification.filler,
    "Warehouse Sign Schematic": ItemClassification.filler,
    "Office Table B Schematic": ItemClassification.filler,
    "Large Pipe Cap Schematic": ItemClassification.filler,
    "Bathroom Stall Door Schematic": ItemClassification.filler,
    "Totebot Head: Percussion, Schematic": ItemClassification.filler,
    "Long I-Beam Schematic": ItemClassification.filler,
    "Office Chair Schematic": ItemClassification.filler,
    "Sickle Down Billboard Schematic": ItemClassification.filler,
    "Packing Table Schematic": ItemClassification.filler,
    "Pipe Corner Schematic": ItemClassification.filler,
    "Net Frame Hatch Schematic": ItemClassification.filler,
    "Metal Storage Floor Schematic": ItemClassification.filler,
    "Square Window Schematic": ItemClassification.filler,
    "Large Pipe Long Schematic": ItemClassification.filler,
    "Crane Top Schematic": ItemClassification.filler,
    "U-Beam Schematic": ItemClassification.filler,
    "Small Rectangular Window Schematic": ItemClassification.filler,
    "Holder Support Leg Base Schematic": ItemClassification.filler,
    "Sunshake Vending Machine Schematic": ItemClassification.filler,
    "Calendar Schematic": ItemClassification.filler,
    "Generator A Schematic": ItemClassification.filler,
    "Warehouse Square Light Schematic": ItemClassification.filler,
    "Window With Blinds Schematic": ItemClassification.filler,
    "Ship Shelf Schematic": ItemClassification.filler,
    "Large Narrow Warehouser Ramp Schematic": ItemClassification.filler,
    "Industrial Beam Short Schematic": ItemClassification.filler,
    "Cement Mix Schematic": ItemClassification.filler,
    "Staircase Ramp Schematic": ItemClassification.filler,
    "Garment Box Common Schematic": ItemClassification.filler,
    "Giant Pipe Schematic": ItemClassification.filler,
    "Tubes Short Schematic": ItemClassification.filler,
    "Rounded Frame Corner Schematic": ItemClassification.filler,
    "Old Restroom Mirror Schematic": ItemClassification.filler,
    "Large Pipe Mount Schematic": ItemClassification.filler,
    "Metal Storage Ramp Schematic": ItemClassification.filler,
    "Ship Ceiling Ventilation Schematic": ItemClassification.filler,
    "Giant Pipe Holder Schematic": ItemClassification.filler,
    "Generator Tank Schematic": ItemClassification.filler,
    "Large Tank Schematic": ItemClassification.filler,
    "Sound Isolation Small Schematic": ItemClassification.filler,
    "Warehouse Spotlight Schematic": ItemClassification.filler,
    "Fuse Box Schematic": ItemClassification.filler,
    "Table Support Schematic": ItemClassification.filler,
    "Fan Base Schematic": ItemClassification.filler,
    "Metal Column Schematic": ItemClassification.filler,
    "Wood Stairs Schematic": ItemClassification.filler,
    "Wires Short Schematic": ItemClassification.filler,
    "Banner Holder Schematic": ItemClassification.filler,
    "Duct Join Schematic": ItemClassification.filler,
    "Concave Wedge Schematic": ItemClassification.filler,
    "Steel Support Bracket Schematic": ItemClassification.filler,
    "Holder Support Leg Schematic": ItemClassification.filler,
    "Construction Zone Sign Schematic": ItemClassification.filler,
    "Unfolded Grow Box Schematic": ItemClassification.filler,
    "Wrapping Roll Schematic": ItemClassification.filler,
    "Ventilation Frame Schematic": ItemClassification.filler,
    "Hay Bale Schematic": ItemClassification.filler,
    "Old Fruit Stand Schematic": ItemClassification.filler,
    "Large Rectangular Window Schematic": ItemClassification.filler,
    "Warehouse Ventilation Short Schematic": ItemClassification.filler,
    "Office Sign Schematic": ItemClassification.filler,
    "Big Pot Schematic": ItemClassification.filler,
    "Generator C Schematic": ItemClassification.filler,
    "Garmet Box Epic Schematic": ItemClassification.filler,
    "Wood Cable Spool Schematic": ItemClassification.filler,
    "Warehouse Fluorescent Light Schematic": ItemClassification.filler,
    "Road Sign Base Schematic": ItemClassification.filler,
    "Broken Clock Schematic": ItemClassification.filler,
    "Blueberry Juice Cylinder Schematic": ItemClassification.filler,
    "Beetroot Box Schematic": ItemClassification.filler,
    "Large Warehouse Ramp Schematic": ItemClassification.filler,
    "Generator Coil Segment Schematic": ItemClassification.filler,
    "Vegetable Box Schematic": ItemClassification.filler,
    "Baby Duck Statuette Schematic": ItemClassification.filler,
    "Scaffold Plastic Wall Schematic": ItemClassification.filler,
    "Frame Beam Short Schematic": ItemClassification.filler,
    "Giant Pipe Tee Schematic": ItemClassification.filler,
    "Staircase Short Railing Schematic": ItemClassification.filler,
    "Small Taperolls Schematic": ItemClassification.filler,
    "Generator Pipe Long Schematic": ItemClassification.filler,
    "Refined Matrixium Schematic": ItemClassification.filler,
    "Warehouse Spot Small Schematic": ItemClassification.filler,
    "Staircase Long Railing Schematic": ItemClassification.filler,
    "Generator Pipe Corner Schematic": ItemClassification.filler,
    "Large Pipe Short Schematic": ItemClassification.filler,
    "Oily Toilet Seat Schematic": ItemClassification.filler,
    "Generator Pipe Short Schematic": ItemClassification.filler,
    "Short I-Beam Schematic": ItemClassification.filler,
    "Scaffold Plank Schematic": ItemClassification.filler,
    "Utility Sign Schematic": ItemClassification.filler,
    "Tubes Join Schematic": ItemClassification.filler,
    "Small Potted Plant Schematic": ItemClassification.filler,
    "Unfolded Banana Box Schematic": ItemClassification.filler,
    "Farmer Target Schematic": ItemClassification.filler,
    "Fruit Box Schematic": ItemClassification.filler,
    "Orange Box Schematic": ItemClassification.filler,
    "Metal Window Schematic": ItemClassification.filler,
    "Generator B Schematic": ItemClassification.filler,
    "Wood Freight Shell Schematic": ItemClassification.filler,
    "Shelf Support Schematic": ItemClassification.filler,
    "Crane Panel Schematic": ItemClassification.filler,
    "Tubes Corner Schematic": ItemClassification.filler,
    "File Cabinet Schematic": ItemClassification.filler,
    "Encryptor Base Schematic": ItemClassification.filler,
    "Scaffold Ledger Schematic": ItemClassification.filler,
    "Metal Storage Corner A Schematic": ItemClassification.filler,
    "Crane Hook Schematic": ItemClassification.filler,
    "Giant Pipe Bracer Schematic": ItemClassification.filler,
    "Executive Office Chair Schematic": ItemClassification.filler,
    "Caution Sign Schematic": ItemClassification.filler,
    "Stand Support A Schematic": ItemClassification.filler,
    "Duct Short Schematic": ItemClassification.filler,
    "Warehouse Ventilation Corner Schematic": ItemClassification.filler,
    "Mattress Schematic": ItemClassification.filler,
    "Pipe Join Schematic": ItemClassification.filler,
    "Carpet Spool Holder Schematic": ItemClassification.filler,
    "Totebot Head: Synth, Schematic": ItemClassification.filler,
    "Tomato Juice Cylinder Schematic": ItemClassification.filler,
    "Refined Crystalium Schematic": ItemClassification.filler,
    "Packing Table Holder Schematic": ItemClassification.filler,
    "Storage Sign Schematic": ItemClassification.filler,
    "Staircase Banister Schematic": ItemClassification.filler,
    "Broken Microwave Schematic": ItemClassification.filler,
    "Welcome Sign Schematic": ItemClassification.filler,
    "Shack Awning Schematic": ItemClassification.filler,
    "Danger Sign Schematic": ItemClassification.filler,
    "Standard Box Schematic": ItemClassification.filler,
    "Crane Wheel Schematic": ItemClassification.filler,
    "Metal Storage Corner B Schematic": ItemClassification.filler,
    "Base Extension Schematic": ItemClassification.filler,
    "Tall Shelf Support Schematic": ItemClassification.filler,
    "Shelf Schematic": ItemClassification.filler,
    "Frame Beam Light Schematic": ItemClassification.filler,
    "Encryptor Base Plate Schematic": ItemClassification.filler,
    "Udder Decoration Schematic": ItemClassification.filler,
    "Do Not Enter Sign Schematic": ItemClassification.filler,
    "Satellite Reflector Disc Schematic": ItemClassification.filler,
    "Toilet Paper Schematic": ItemClassification.filler,
    "Packing Sign Schematic": ItemClassification.filler,
    "Tower Pole Schematic": ItemClassification.filler,
    "Potted Vine Plant Schematic": ItemClassification.filler,
    "Warehouse Wall Light Schematic": ItemClassification.filler,
    "Shack Light Schematic": Item.filler,
    "Crane Hook Block Schematic": ItemClassification.filler,
    "Metal Storage Handle Schematic": ItemClassification.filler,
    "Water Tank Schematic": ItemClassification.filler,
    "Scaffolding Step Schematic": ItemClassification.filler,
    "Large Metal Storage Lamp Schematic": ItemClassification.filler,
    "Paint Bucket Schematic": ItemClassification.filler,
    "Crane Cable Roll Schematic": ItemClassification.filler,
    "Small Steel Bracket Schematic": ItemClassification.filler,
    "Staircase Wedge Schematic": ItemClassification.filler,
    "Main Humidifier Schematic": ItemClassification.filler,
    "Concrete Block Mould Schematic": ItemClassification.filler,
    "Potted Blooming Cactus Schematic": ItemClassification.filler,
    "Potted Blue Flower Schematic": ItemClassification.filler,
    "Small Tank Schematic": ItemClassification.filler,
    "Shelf Pillar Schematic": ItemClassification.filler,
    "Handle Schematic": ItemClassification.filler,
    "Generator E Schematic": ItemClassification.filler,
    "Fan Blade Schematic": ItemClassification.filler,
    "Generator Pipe Four Way Schematic": ItemClassification.filler,
    "Wires Concave Bend Schematic": ItemClassification.filler,
    "Banner Schematic": ItemClassification.filler,
    "Onion Box Schematic": ItemClassification.filler,
    "Industrial Beam End Schematic": ItemClassification.filler,
    "Metal Support Schematic": ItemClassification.filler,
    "Unfolded Onion Box Schematic": ItemClassification.filler,
    "Mug Schematic": ItemClassification.filler,
    "Metal Storage Beam Schematic": ItemClassification.filler,
    "Nut Schematic": ItemClassification.filler,
    "Screw Schematic": ItemClassification.filler,
    "Mannequin Boot Schematic": ItemClassification.filler,
    "Falling Objects Sign Schematic": ItemClassification.filler,
    "Shack Half Wall Schematic": ItemClassification.filler,
    "Mannequin Hand Schematic": ItemClassification.filler,
    "Wooden Crate Schematic": ItemClassification.filler,
    "Slippery Surface Sign Schematic": ItemClassification.filler,
    "Kitchen Counter Schematic": ItemClassification.filler,
    "Duct End Schematic": ItemClassification.filler,
    "License Plate Schematic": ItemClassification.filler,
    "Pipe Short Schematic": ItemClassification.filler,
    "Traffic Sign Schematic": ItemClassification.filler,
    "Staircase Landing Schematic": ItemClassification.filler,
    "Maintenance Ship Door Schematic": ItemClassification.filler,
    "Tower Pole Top Schematic": ItemClassification.filler,
    "Open Sign Schematic": ItemClassification.filler,
    "Paper Stack Schematic": ItemClassification.filler,
    "Duct Holder Schematic": ItemClassification.filler,
    "Toilet Schematic": ItemClassification.filler,
    "Pillow Schematic": ItemClassification.filler,
    "Potted Seed Plant Schematic": ItemClassification.filler,
    "Barrier Stand Schematic": ItemClassification.filler,
    "Broken Concrete Medium Schematic": ItemClassification.filler,
    "Broken Concrete Small Schematic": ItemClassification.filler,
    "Locker Schematic": ItemClassification.filler,
    "Plant Container Schematic": ItemClassification.filler,
    "Industrial Beam Long Schematic": ItemClassification.filler,
    "Shack Shade Sails Schematic": ItemClassification.filler,
    "Cubicle Wall Schematic": ItemClassification.filler,
    "Plunger Schematic": ItemClassification.filler,
    "Farmbot Target Schematic": ItemClassification.filler,
    "Refined Lemonium Schematic": ItemClassification.filler,
    "Potted Cactus Schematic": ItemClassification.filler,
    "Metallic Tube Straight Schematic": ItemClassification.filler,
    "Produce Billboard Schematic": ItemClassification.filler,
    "Refined Nimbolium Schematic": ItemClassification.filler,
    "Frame Beam End Schematic": ItemClassification.filler,
    "Metallic Tube Bend Schematic": ItemClassification.filler,
    "Crane Body Schematic": ItemClassification.filler,
    "Pack Instructions Sign Schematic": ItemClassification.filler,
    "Staircase Step Schematic": ItemClassification.filler,
    "Warehouse Ventilation Tee Schematic": ItemClassification.filler,
    "Frame Beam Long Schematic": ItemClassification.filler,
    "Industrial Beam Crossing Schematic": ItemClassification.filler,
    "Fridge Schematic": ItemClassification.filler,
    "Metallic Tube Schematic": ItemClassification.filler,
    "Medium Tank Schematic": ItemClassification.filler,
    "Construction Pallet Schematic": ItemClassification.filler,
    "Stacked Crates Schematic": ItemClassification.filler,
    "Women Sign Schematic": ItemClassification.filler,
    "Recycling Bin Schematic": ItemClassification.filler,
    "Generator D Schematic": ItemClassification.filler,
    "Potted Plant Schematic": ItemClassification.filler,
    "Work Light Schematic": ItemClassification.filler,
    "Stand Support Base Schematic": ItemClassification.filler,
    "Generator Pipe Holder Schematic": ItemClassification.filler,
    "Holder Support Bend Schematic": ItemClassification.filler,
    "Reflector Antenna Schematic": ItemClassification.filler,
    "Warehouse Ventilation Drum Schematic": ItemClassification.filler,
    "Antenna Schematic": ItemClassification.filler,
    "Cucumber Box Schematic": ItemClassification.filler,
    "Stand Support Long Schematic": ItemClassification.filler,
    "Support Pillar Schematic": ItemClassification.filler,
    "I-Beam End Schematic": ItemClassification.filler,
    "Wood Box Schematic": ItemClassification.filler,
    "Wires Convex Bend Schematic": ItemClassification.filler,
    "Duct Corner Schematic": ItemClassification.filler,
    "Carrot Box Schematic": ItemClassification.filler,

    "Extra Nothing": ItemClassification.filler,
}

item_name_groups = {

    "Grow Lab Keys": [
        "Grow Lab Key 1",
        "Grow Lab Key 2",
        "Grow Lab Key 3",
        "Grow Lab Key 4",
        "Grow Lab Key 5",
        "Grow Lab Key 6",
        "Grow Lab Key 7",
    ],

    "Bots": [
        "Craftbot Unlock",
        "Refinebot Unlock",
        "Cookbot Unlock",
        "Dressbot Unlock",
        "Resource Collector Unlock",
    ],

    "Plants": [
        "Cotton Seed Unlock",
        "Pigment Flower Seed Unlock",
        "Potato Seed Unlock",
        "Tomato Seed Unlock",
        "Carrot Seed Unlock",
        "Redbeet Seed Unlock",
        "Banana Seed Unlock",
        "Chili Seed Unlock",
        "Blueberry Seed Unlock",
        "Orange Seed Unlock",
        "Broccoli Seed Unlock",
        "Pineapple Seed Unlock",
    ],

    "Access Cards": [
        "Access Card 2",
        "Access Card 3",
        "Access Card 4",
    ],

    "Driving Seats": [
        "Driver's Seat Schematic",
        "Driver's Saddle Seat Schematic",
    ],

    "Engines": [
        "Gas Engine Schematic",
        "Electric Engine Schematic",
    ],

    "Spud Guns": [
        "Scrap Spud Gun Schematic",
        "Spud Gun Schematic",
        "Spud Shotgun Schematic",
        "Spudling Gun Schematic",
    ],

    "Scare Items": [
        "Drill Schematic",
        "Saw Blade Schematic",
    ],

    "Wheels": [
        "Wire Wheel Schematic",
        "Sticky Wheel Schematic",
        "Monster Wheel Schematic",
        "Monster Wheel Big Schematic",
        "Dekotora Wheel",
        "Dekotora Big Wheel",
        "Wheel Schematic",
        "Big Wheel Schematic",
        "Crane Wheel Schematic",
    ],

    "Early Blocks": [
        "Wood Block Level 1 Schematic",
        "Metal Block Level 1 Schematic",
    ],

    "Good Blocks": [
        "Wood Block Level 2 Schematic",
        "Metal Block Level 2 Schematic",
        "Concrete Block Level 1 Schematic",
        "Brick Block Schematic",
    ],

    "Farm Parts": [
        "Water Container Schematic",
        "Water Cannon Schematic",
        "Piston Schematic",
        "Logic Gate Schematic",
        "Sensor Schematic",
        "Respawn Bed Schematic",
        "Concrete Block Level 1 Schematic",
        "Bearing Schematic",
        "Switch Schematic",
        "Connect Tool Schematic",
        "Weld Tool Schematic",
        "Metal Block Level 1 Schematic",
        "Sand Block Schematic",
        "Button Schematic",
        "Controller Schematic",
        "Vacuum Pump Schematic",
        "Soil Bag Schematic",
        "Metal Block Level 2 Schematic",
        "Glue Schematic",
        "Paint Ammo Schematic",
    ],

    "Mine Parts": [
        "Turret Seat Schematic",
        "Sticky Wheel Schematic",
        "Piston Schematic",
        "Chemical Container Schematic",
        "Plasma Drill Schematic",
        "Metal Block Level 1 Schematic",
        "Metal Block Level 2 Schematic",
        "Bearing Schematic",
        "Switch Schematic",
        "Connect Tool Schematic",
        "Button Schematic",
        "Controller Schematic",
        "Battery Container Schematic",
        "Battery Schematic",
    ],

}


class ScrapMechanicItem(Item):
    game = "Scrap Mechanic"


def get_random_filler_item_name(world: ScrapMechanicWorld) -> str:
    return "Extra Nothing"

#def create_item_with_correct_classification(world: ScrapMechanicWorld, name: str) -> ScrapMechanicItem:
#    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]
#    if name == "Elena's Revenge Unlock":
#        classification = ItemClassification.progression

#    return ScrapMechanicItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: ScrapMechanicWorld) -> None:
    itempool: list[Item] = [

        world.create_item("New Best Friend Whistle"),

        world.create_item("Grow Lab Key 1"),
        world.create_item("Net Block Schematic"),
        world.create_item("Punched Steel Blocks Schematic"),

        world.create_item("Large Chest Schematic"),
        world.create_item("Beehive Schematic"),
        world.create_item("Freezer Schematic"),
        world.create_item("Spud Shotgun Schematic"),
        world.create_item("Thruster Schematic"),
        world.create_item("XXL Chest Schematic"),
        world.create_item("Fireworks Schematic"),
    ]

    world.push_precollected(world.create_item("Scrap Gas Engine Schematic"))
    world.push_precollected(world.create_item("Scrap Driver's Seat Schematic"))
    world.push_precollected(world.create_item("Scrap Seat Schematic"))
    world.push_precollected(world.create_item("Scrap Wheel Schematic"))
    world.push_precollected(world.create_item("Bearing Schematic"))
    world.push_precollected(world.create_item("Connect Tool Schematic"))
    world.push_precollected(world.create_item("Switch Schematic"))
    world.push_precollected(world.create_item("Gasoline Schematic"))
    world.push_precollected(world.create_item("Portable Craftbot Schematic"))


    if world.options.GrowlabAmount >= 2:
        itempool.append(world.create_item("Grow Lab Key 2"))
        itempool.append(world.create_item("Glass Tile Block Schematic"))
        itempool.append(world.create_item("Barrier Block Schematic"))
    else:
        if not world.options.RandomizePlantUnlocks:
            itempool.append(world.create_item("Redbeet Seed Unlock"))

    if world.options.GrowlabAmount >= 3:
        itempool.append(world.create_item("Grow Lab Key 3"))
        itempool.append(world.create_item("Plastic Block Schematic"))
        itempool.append(world.create_item("Bubble Plastic Block Schematic"))
    else:
        if not world.options.RandomizePlantUnlocks:
            itempool.append(world.create_item("Banana Seed Unlock"))

    if world.options.GrowlabAmount >= 4:
        itempool.append(world.create_item("Grow Lab Key 4"))
        itempool.append(world.create_item("Tile Block Schematic"))
        itempool.append(world.create_item("Brick Block Schematic"))
        itempool.append(world.create_item("Restroom Block Schematic"))
    else:
        if not world.options.RandomizePlantUnlocks:
            itempool.append(world.create_item("Blueberry Seed Unlock"))

    if world.options.GrowlabAmount >= 5:
        itempool.append(world.create_item("Grow Lab Key 5"))
        itempool.append(world.create_item("Concrete Slab Block Schematic"))
        itempool.append(world.create_item("Striped Net Block Schematic"))
        itempool.append(world.create_item("Square Mesh Block Schematic"))
    else:
        if not world.options.RandomizePlantUnlocks:
            itempool.append(world.create_item("Orange Seed Unlock"))

    if world.options.GrowlabAmount >= 6:
        itempool.append(world.create_item("Grow Lab Key 6"))
        itempool.append(world.create_item("Diamond Plate Block Schematic"))
        itempool.append(world.create_item("Extruded Metal Block Schematic"))
        itempool.append(world.create_item("Aluminum Block Schematic"))
    else:
        if not world.options.RandomizePlantUnlocks:
            itempool.append(world.create_item("Broccoli Seed Unlock"))

    if world.options.GrowlabAmount == 7:
        itempool.append(world.create_item("Grow Lab Key 7"))
        itempool.append(world.create_item("Cracked Concrete Block Schematic"))
        itempool.append(world.create_item("Worn Metal Block Schematic"))
        itempool.append(world.create_item("Rusted Metal Block Schematic"))
        itempool.append(world.create_item("Plaster Block Schematic"))
        itempool.append(world.create_item("Painted Wall Block Schematic"))
        itempool.append(world.create_item("Insulation Block Schematic"))
    else:
        if not world.options.RandomizePlantUnlocks:
            itempool.append(world.create_item("Pineapple Seed Unlock"))


    if world.options.RandomizePlantUnlocks:
        itempool.append(world.create_item("Cotton Seed Unlock"))
        itempool.append(world.create_item("Pigment Flower Seed Unlock"))
        itempool.append(world.create_item("Potato Seed Unlock"))
        itempool.append(world.create_item("Tomato Seed Unlock"))
        itempool.append(world.create_item("Carrot Seed Unlock"))
        itempool.append(world.create_item("Redbeet Seed Unlock"))
        itempool.append(world.create_item("Banana Seed Unlock"))
        itempool.append(world.create_item("Chili Seed Unlock"))
        itempool.append(world.create_item("Blueberry Seed Unlock"))
        itempool.append(world.create_item("Orange Seed Unlock"))
        itempool.append(world.create_item("Broccoli Seed Unlock"))
        itempool.append(world.create_item("Pineapple Seed Unlock"))


    if world.options.MainQuestSanity == 1 or world.options.MainQuestSanity == 2:
        itempool.append(world.create_item("Respawn Bed Schematic"))
        itempool.append(world.create_item("Saw Blade Schematic"))
        itempool.append(world.create_item("Gas Container Schematic"))
        itempool.append(world.create_item("Fire Extinguisher Schematic"))

        if not world.options.SpudGunSanity:
            itempool.append(world.create_item("Spud Gun Schematic"))

        if not world.options.MineSanity:
            itempool.append(world.create_item("Access Card 2"))
            itempool.append(world.create_item("Access Card 3"))
            itempool.append(world.create_item("Access Card 4"))


    if world.options.SupplyQuestSanity == 1 or world.options.SupplyQuestSanity == 2:
        itempool.append(world.create_item("Piston Schematic"))
        itempool.append(world.create_item("Drill Schematic"))
        itempool.append(world.create_item("Fertilizer Schematic"))
        itempool.append(world.create_item("Water Container Schematic"))
        itempool.append(world.create_item("Water Cannon Schematic"))
        itempool.append(world.create_item("Potato Ammo Container Schematic"))
        itempool.append(world.create_item("Mountable Spud Gun Schematic"))
        itempool.append(world.create_item("Cornade Schematic"))
        itempool.append(world.create_item("Battery Container Schematic"))
        itempool.append(world.create_item("Electric Engine Schematic"))
        itempool.append(world.create_item("Alarm Clock Schematic"))
        itempool.append(world.create_item("Spaceship Floor Block Schematic"))
        itempool.append(world.create_item("Spaceship Block Schematic"))
        itempool.append(world.create_item("Growbed Schematic"))

        if not world.options.SpudGunSanity:
            itempool.append(world.create_item("Scrap Spud Gun Schematic"))
            itempool.append(world.create_item("Hot Potato Schematic"))
            itempool.append(world.create_item("Fire Launcher Schematic"))


    if world.options.SideQuestSanity:
        itempool.append(world.create_item("Bonsai Tree Schematic"))
        itempool.append(world.create_item("Flytrap Plant Schematic"))
        itempool.append(world.create_item("Green Totebot Statue Schematic"))
        itempool.append(world.create_item("Blue Totebot Statue Schematic"))
        itempool.append(world.create_item("Yellow Totebot Statue Schematic"))
        itempool.append(world.create_item("Red Totebot Statue Schematic"))


    if world.options.FarmerQuestSanity:
        itempool.append(world.create_item("Table Lamp Schematic"))
        itempool.append(world.create_item("Bowl Schematic"))
        itempool.append(world.create_item("Coffee Pot Schematic"))
        itempool.append(world.create_item("Male Mechanic Statue Schematic"))
        itempool.append(world.create_item("Female Mechanic Statue Schematic"))
        itempool.append(world.create_item("Maintenance Ship Statue Schematic"))
        itempool.append(world.create_item("Safe Schematic"))
        itempool.append(world.create_item("Bowling Ball Schematic"))
        itempool.append(world.create_item("Ivy Pipe Straight Schematic"))
        itempool.append(world.create_item("Ivy Pipe Bend Schematic"))
        itempool.append(world.create_item("Ivy Pipe T Schematic"))
        itempool.append(world.create_item("Lattice Panel Schematic"))
        itempool.append(world.create_item("Door Handle Schematic"))
        itempool.append(world.create_item("Modular Sofa Schematic"))
        itempool.append(world.create_item("Modular Sofa Armrest Schematic"))
        itempool.append(world.create_item("Lowrider Plaque Schematic"))
        itempool.append(world.create_item("Wire Wheel Schematic"))
        itempool.append(world.create_item("Wind Shield Schematic"))
        itempool.append(world.create_item("Car Front Panel Schematic"))
        itempool.append(world.create_item("Car Back Panel Schematic"))
        itempool.append(world.create_item("Car Bumper Schematic"))
        itempool.append(world.create_item("Back Mirror Schematic"))
        itempool.append(world.create_item("Side Mirror Schematic"))
        itempool.append(world.create_item("Synth Schematic"))
        itempool.append(world.create_item("Computer Schematic"))
        itempool.append(world.create_item("Fountain Schematic"))
        itempool.append(world.create_item("Gas Stove Schematic"))
        itempool.append(world.create_item("Kitchen Pot Schematic"))
        itempool.append(world.create_item("Woc Picture Schematic"))


    if world.options.ScrapperQuestSanity:
        itempool.append(world.create_item("Farmbot Statue Schematic"))
        itempool.append(world.create_item("Gold Platinum Bearing Schematic"))
        itempool.append(world.create_item("Lava Lamp Schematic"))
        itempool.append(world.create_item("Anvil Schematic"))
        itempool.append(world.create_item("Beach Ball Schematic"))
        itempool.append(world.create_item("Bottle Garden Schematic"))


    if world.options.BuildBotSanity:
        itempool.append(world.create_item("Craftbot Unlock"))
        itempool.append(world.create_item("Refinebot Unlock"))
        itempool.append(world.create_item("Cookbot Unlock"))
        itempool.append(world.create_item("Dressbot Unlock"))
        itempool.append(world.create_item("Resource Collector Unlock"))
    else:
        world.push_precollected(world.create_item("Craftbot Unlock"))
        world.push_precollected(world.create_item("Refinebot Unlock"))
        world.push_precollected(world.create_item("Cookbot Unlock"))
        world.push_precollected(world.create_item("Dressbot Unlock"))
        world.push_precollected(world.create_item("Resource Collector Unlock"))


    if world.options.Schembot:
        itempool.append(world.create_item("Schematic Bot Unlock"))
    else:
        world.push_precollected(world.create_item("Schematic Bot Unlock"))


    if world.options.SpudGunSanity:
        itempool.append(world.create_item("Scrap Spud Gun Schematic"))
        itempool.append(world.create_item("Spud Gun Schematic"))
        itempool.append(world.create_item("Spudling Gun Schematic"))
        itempool.append(world.create_item("Fire Launcher Schematic"))
        itempool.append(world.create_item("Hot Potato Schematic"))


    if world.options.KeySanity:
        itempool.append(world.create_item("Lift Unlock"))
        itempool.append(world.create_item("Sledge Hammer Unlock"))
        itempool.append(world.create_item("Log Book Unlock"))

    else:
        world.push_precollected(world.create_item("Lift Unlock"))
        world.push_precollected(world.create_item("Sledge Hammer Unlock"))
        world.push_precollected(world.create_item("Log Book Unlock"))


    if world.options.TraderSanity == 1 or world.options.TraderSanity == 2:
        itempool.append(world.create_item("Timer Schematic"))
        itempool.append(world.create_item("Sensor Schematic"))
        itempool.append(world.create_item("Logic Gate Schematic"))
        itempool.append(world.create_item("Ladder Schematic"))
        itempool.append(world.create_item("Driver's Saddle Seat Schematic"))
        itempool.append(world.create_item("Saddle Seat Schematic"))
        itempool.append(world.create_item("Sport Suspension With Bearing Schematic"))
        itempool.append(world.create_item("Off-Road Suspension With Bearing Schematic"))
        itempool.append(world.create_item("Carpet Block Schematic"))
        itempool.append(world.create_item("Path Light Block Schematic"))
        itempool.append(world.create_item("Armored Glass Block Schematic"))
        itempool.append(world.create_item("Concrete Big Foundation Schematic"))
        itempool.append(world.create_item("Concrete Small Foundation Schematic"))
        itempool.append(world.create_item("Concrete Pillar Schematic"))
        itempool.append(world.create_item("Concrete Big Barrier Schematic"))
        itempool.append(world.create_item("Concrete Small Barrier Schematic"))


    if world.options.MineSanity == 1 or world.options.MineSanity == 2:
        if not world.options.RandomizePlantUnlocks:
            itempool.append(world.create_item("Chili Seed Unlock"))

        itempool.append(world.create_item("Crushbot Unlock"))
        itempool.append(world.create_item("Prospectorbot Unlock"))
        itempool.append(world.create_item("Sawbot Unlock"))

        itempool.append(world.create_item("Plasma Drill Schematic"))
        itempool.append(world.create_item("Turret Seat Schematic"))
        itempool.append(world.create_item("Sticky Wheel Schematic"))
        itempool.append(world.create_item("Chemical Container Schematic"))
        itempool.append(world.create_item("Clay Schematic"))
        itempool.append(world.create_item("Glowstick Schematic"))
        itempool.append(world.create_item("Circuit Board Schematic"))
        itempool.append(world.create_item("Small Explosive Canister Schematic"))
        itempool.append(world.create_item("Large Explosive Canister Schematic"))
        itempool.append(world.create_item("Spudling Gun Schematic"))
        itempool.append(world.create_item("Clay Gun Schematic"))
        itempool.append(world.create_item("Mountable Glow Gun Schematic"))
        itempool.append(world.create_item("Sunshake Schematic"))
        itempool.append(world.create_item("Range Light Schematic"))
        itempool.append(world.create_item("Range Light Large Schematic"))
        itempool.append(world.create_item("Fancy Bed Schematic"))
        itempool.append(world.create_item("Tier 3 Wood Block Schematic"))
        itempool.append(world.create_item("Tier 3 Concrete Block Schematic"))
        itempool.append(world.create_item("Tier 3 Metal Block Schematic"))
        itempool.append(world.create_item("Fancy Carpet Block Schematic"))
        itempool.append(world.create_item("Scrap Canister Frame Schematic"))
        itempool.append(world.create_item("Scrap Barrier Schematic"))
        itempool.append(world.create_item("Scrap Beam Schematic"))
        itempool.append(world.create_item("Scrap Stair Schematic"))
        itempool.append(world.create_item("Scrap Cube Schematic"))
        itempool.append(world.create_item("Monster Wheel Schematic"))
        itempool.append(world.create_item("Monster Wheel Big Schematic"))


    if world.options.InitialSchematics:
        itempool.append(world.create_item("Paint Tool Schematic"))
        itempool.append(world.create_item("Weld Tool Schematic"))
        itempool.append(world.create_item("Cardboard Block Schematic"))
        itempool.append(world.create_item("Wood Block Level 1 Schematic"))
        itempool.append(world.create_item("Wood Block Level 2 Schematic"))
        itempool.append(world.create_item("Metal Block Level 1 Schematic"))
        itempool.append(world.create_item("Metal Block Level 2 Schematic"))
        itempool.append(world.create_item("Sand Block Schematic"))
        itempool.append(world.create_item("Concrete Block Level 1 Schematic"))
        itempool.append(world.create_item("Concrete Block Level 2 Schematic"))
        itempool.append(world.create_item("Glass Block Schematic"))
        itempool.append(world.create_item("Button Schematic"))
        itempool.append(world.create_item("Sport Suspension Schematic"))
        itempool.append(world.create_item("Off-Road Suspension Schematic"))
        itempool.append(world.create_item("Gas Engine Schematic"))
        itempool.append(world.create_item("Driver's Seat Schematic"))
        itempool.append(world.create_item("Seat Schematic"))
        itempool.append(world.create_item("Controller Schematic"))
        itempool.append(world.create_item("Small Digital Sign Schematic"))
        itempool.append(world.create_item("Medium Digital Sign Schematic"))
        itempool.append(world.create_item("Large Digital Sign Schematic"))
        itempool.append(world.create_item("Radio Schematic"))
        itempool.append(world.create_item("Horn Schematic"))
        itempool.append(world.create_item("Scrap Chest Schematic"))
        itempool.append(world.create_item("Small Chest Schematic"))
        itempool.append(world.create_item("Vacuum Pump Schematic"))
        itempool.append(world.create_item("Vacuum Pipe Schematic"))
        itempool.append(world.create_item("Vacuum Pipe Corner Schematic"))
        itempool.append(world.create_item("Vacuum Pipe T Schematic"))
        itempool.append(world.create_item("Water Bucket Schematic"))
        itempool.append(world.create_item("Soil Bag Schematic"))
        itempool.append(world.create_item("Water Schematic"))
        itempool.append(world.create_item("Chemical Schematic"))
        itempool.append(world.create_item("Crude Oil Schematic"))
        itempool.append(world.create_item("Glue Schematic"))
        itempool.append(world.create_item("Paint Ammo Schematic"))
        itempool.append(world.create_item("Ember Schematic"))
        itempool.append(world.create_item("Wheel Schematic"))
        itempool.append(world.create_item("Big Wheel Schematic"))
        itempool.append(world.create_item("Beacon Schematic"))
        itempool.append(world.create_item("Headlight Schematic"))
        itempool.append(world.create_item("Solid Net Block Schematic"))
        itempool.append(world.create_item("Small Pipe Short Schematic"))
        itempool.append(world.create_item("Small Pipe Long Schematic"))
        itempool.append(world.create_item("Small Pipe Bend Schematic"))
        itempool.append(world.create_item("Small Pipe Tee Schematic"))
        itempool.append(world.create_item("Small Pipe Corner Schematic"))
        itempool.append(world.create_item("Small Pipe Four Way Schematic"))
        itempool.append(world.create_item("Small Pipe Four Way Tee Schematic"))
        itempool.append(world.create_item("Small Pipe Five Way Schematic"))
        itempool.append(world.create_item("Small Pipe Six Way Schematic"))
        itempool.append(world.create_item("Large Windshield Schematic"))
        itempool.append(world.create_item("Small Windshield Schematic"))
    else:
        world.push_precollected(world.create_item("Paint Tool Schematic"))
        world.push_precollected(world.create_item("Weld Tool Schematic"))
        world.push_precollected(world.create_item("Cardboard Block Schematic"))
        world.push_precollected(world.create_item("Wood Block Level 1 Schematic"))
        world.push_precollected(world.create_item("Wood Block Level 2 Schematic"))
        world.push_precollected(world.create_item("Metal Block Level 1 Schematic"))
        world.push_precollected(world.create_item("Metal Block Level 2 Schematic"))
        world.push_precollected(world.create_item("Sand Block Schematic"))
        world.push_precollected(world.create_item("Concrete Block Level 1 Schematic"))
        world.push_precollected(world.create_item("Concrete Block Level 2 Schematic"))
        world.push_precollected(world.create_item("Glass Block Schematic"))
        world.push_precollected(world.create_item("Button Schematic"))
        world.push_precollected(world.create_item("Sport Suspension Schematic"))
        world.push_precollected(world.create_item("Off-Road Suspension Schematic"))
        world.push_precollected(world.create_item("Gas Engine Schematic"))
        world.push_precollected(world.create_item("Driver's Seat Schematic"))
        world.push_precollected(world.create_item("Seat Schematic"))
        world.push_precollected(world.create_item("Controller Schematic"))
        world.push_precollected(world.create_item("Small Digital Sign Schematic"))
        world.push_precollected(world.create_item("Medium Digital Sign Schematic"))
        world.push_precollected(world.create_item("Large Digital Sign Schematic"))
        world.push_precollected(world.create_item("Radio Schematic"))
        world.push_precollected(world.create_item("Horn Schematic"))
        world.push_precollected(world.create_item("Scrap Chest Schematic"))
        world.push_precollected(world.create_item("Small Chest Schematic"))
        world.push_precollected(world.create_item("Vacuum Pump Schematic"))
        world.push_precollected(world.create_item("Vacuum Pipe Schematic"))
        world.push_precollected(world.create_item("Vacuum Pipe Corner Schematic"))
        world.push_precollected(world.create_item("Vacuum Pipe T Schematic"))
        world.push_precollected(world.create_item("Water Bucket Schematic"))
        world.push_precollected(world.create_item("Soil Bag Schematic"))
        world.push_precollected(world.create_item("Water Schematic"))
        world.push_precollected(world.create_item("Chemical Schematic"))
        world.push_precollected(world.create_item("Crude Oil Schematic"))
        world.push_precollected(world.create_item("Glue Schematic"))
        world.push_precollected(world.create_item("Paint Ammo Schematic"))
        world.push_precollected(world.create_item("Ember Schematic"))
        world.push_precollected(world.create_item("Wheel Schematic"))
        world.push_precollected(world.create_item("Big Wheel Schematic"))
        world.push_precollected(world.create_item("Beacon Schematic"))
        world.push_precollected(world.create_item("Headlight Schematic"))
        world.push_precollected(world.create_item("Solid Net Block Schematic"))
        world.push_precollected(world.create_item("Small Pipe Short Schematic"))
        world.push_precollected(world.create_item("Small Pipe Long Schematic"))
        world.push_precollected(world.create_item("Small Pipe Bend Schematic"))
        world.push_precollected(world.create_item("Small Pipe Tee Schematic"))
        world.push_precollected(world.create_item("Small Pipe Corner Schematic"))
        world.push_precollected(world.create_item("Small Pipe Four Way Schematic"))
        world.push_precollected(world.create_item("Small Pipe Four Way Tee Schematic"))
        world.push_precollected(world.create_item("Small Pipe Five Way Schematic"))
        world.push_precollected(world.create_item("Small Pipe Six Way Schematic"))
        world.push_precollected(world.create_item("Large Windshield Schematic"))
        world.push_precollected(world.create_item("Small Windshield Schematic"))



    if world.options.SchematicBoxes:
        itempool.append(world.create_item("Steel Pallet Schematic"))
        itempool.append(world.create_item("Duct Long Schematic"))
        itempool.append(world.create_item("Industrial Beam Four Way Schematic"))
        itempool.append(world.create_item("Small Narrow Warehouse Ramp Schematic"))
        itempool.append(world.create_item("Valve Schematic"))
        itempool.append(world.create_item("Wires Long Schematic"))
        itempool.append(world.create_item("Stop Sign Schematic"))
        itempool.append(world.create_item("Giant Pipe Glass Long Schematic"))
        itempool.append(world.create_item("Pipe Long Schematic"))
        itempool.append(world.create_item("Berry BillBoard Schematic"))
        itempool.append(world.create_item("Large Pipe Join Schematic"))
        itempool.append(world.create_item("Scaffold Frame Schematic"))
        itempool.append(world.create_item("Ventilation Grid Schematic"))
        itempool.append(world.create_item("Water Dispenser Schematic"))
        itempool.append(world.create_item("Shack Roof Schematic"))
        itempool.append(world.create_item("Mop Set Schematic"))
        itempool.append(world.create_item("Carpet Roll Schematic"))
        itempool.append(world.create_item("Window Schematic"))
        itempool.append(world.create_item("Warehouse Sink Schematic"))
        itempool.append(world.create_item("Encryptor Holder Schematic"))
        itempool.append(world.create_item("Broken Concrete Large Schematic"))
        itempool.append(world.create_item("Open Plant Container Schematic"))
        itempool.append(world.create_item("Warehouse Crate Schematic"))
        itempool.append(world.create_item("Stand Support Center Schematic"))
        itempool.append(world.create_item("Window With Curtains Schematic"))
        itempool.append(world.create_item("Air Conditioner Schematic"))
        itempool.append(world.create_item("Grass Container Schematic"))
        itempool.append(world.create_item("Beware Farmbots Sign Schematic"))
        itempool.append(world.create_item("Large Support Structure Schematic"))
        itempool.append(world.create_item("Totebot Head: Bass, Schematic"))
        itempool.append(world.create_item("Warehouse Wide Spotlight Schematic"))
        itempool.append(world.create_item("Giant Pipe Glass Corner Schematic"))
        itempool.append(world.create_item("Large Pipe Corner Schematic"))
        itempool.append(world.create_item("Frame Beam Corner Schematic"))
        itempool.append(world.create_item("Banana Box Schematic"))
        itempool.append(world.create_item("Ship Blinds Schematic"))
        itempool.append(world.create_item("Office Table A Schematic"))
        itempool.append(world.create_item("Exit Sign Schematic"))
        itempool.append(world.create_item("Generator Pipe Tee Schematic"))
        itempool.append(world.create_item("Hollow Concrete Schematic"))
        itempool.append(world.create_item("Totebot Head: Blip, Schematic"))
        itempool.append(world.create_item("Satellite Dish Schematic"))
        itempool.append(world.create_item("Stand Support Schematic"))
        itempool.append(world.create_item("Packing Lamp Schematic"))
        itempool.append(world.create_item("I-Beam Holder Schematic"))
        itempool.append(world.create_item("Staircase Baluster Schematic"))
        itempool.append(world.create_item("Traffic Cone Schematic"))
        itempool.append(world.create_item("Office Chair Base Schematic"))
        itempool.append(world.create_item("Warehouse Ventilation Mount"))
        itempool.append(world.create_item("Large Taperoll Schematic"))
        itempool.append(world.create_item("Hard Work Sign Schematic"))
        itempool.append(world.create_item("Man Sign Schematic"))
        itempool.append(world.create_item("Net Fence Schematic"))
        itempool.append(world.create_item("Sale Sign Schematic"))
        itempool.append(world.create_item("Herbs Pot Schematic"))
        itempool.append(world.create_item("Generator Coil Corner Schematic"))
        itempool.append(world.create_item("Cup Holder Schematic"))
        itempool.append(world.create_item("Haystack Schematic"))
        itempool.append(world.create_item("Scaffold Pallet Ramp Schematic"))
        itempool.append(world.create_item("Garmet Box: Rare, Schematic"))
        itempool.append(world.create_item("Fresh Neon Sign Schematic"))
        itempool.append(world.create_item("Crane Loading Floor Schematic"))
        itempool.append(world.create_item("Staircase Railing Join Schematic"))
        itempool.append(world.create_item("Small Support Structure Schematic"))
        itempool.append(world.create_item("Shack Wall Schematic"))
        itempool.append(world.create_item("Tubes Long Schematic"))
        itempool.append(world.create_item("Elevator Sign Schematic"))
        itempool.append(world.create_item("Metal Storage Corner C Schematic"))
        itempool.append(world.create_item("Warehouse Brick Lamp Schematic"))
        itempool.append(world.create_item("Skull Sign Schematic"))
        itempool.append(world.create_item("I-Beam Corner Schematic"))
        itempool.append(world.create_item("Cash Register Schematic"))
        itempool.append(world.create_item("Net Frame Schematic"))
        itempool.append(world.create_item("Large Pipe Extension Schematic"))
        itempool.append(world.create_item("Wires Bend Schematic"))
        itempool.append(world.create_item("Executive Office Chair Foot Schematic"))
        itempool.append(world.create_item("Support Structure Schematic"))
        itempool.append(world.create_item("Trigger Frame Schematic"))
        itempool.append(world.create_item("Corner Brace Schematic"))
        itempool.append(world.create_item("Arrow Sign Schematic"))
        itempool.append(world.create_item("Power Generator Side Schematic"))
        itempool.append(world.create_item("Industrial Beam Corner Schematic"))
        itempool.append(world.create_item("Encryptor Frame Beam Schematic"))
        itempool.append(world.create_item("Small Warehouse Ramp Schematic"))
        itempool.append(world.create_item("Encryptor Frame Top Schematic"))
        itempool.append(world.create_item("Office Table Leg Schematic"))
        itempool.append(world.create_item("Bathtub Schematic"))
        itempool.append(world.create_item("Sink Schematic"))
        itempool.append(world.create_item("Power Station Schematic"))
        itempool.append(world.create_item("Large Pipe Compressor Schematic"))
        itempool.append(world.create_item("Fan Blade Cap Schematic"))
        itempool.append(world.create_item("Giant Pipe Corner Schematic"))
        itempool.append(world.create_item("Industrial Beam Corner Bend Schematic"))
        itempool.append(world.create_item("Refined Coralium Schematic"))
        itempool.append(world.create_item("Sound Isolation Large Schematic"))
        itempool.append(world.create_item("Metal Storage Support Schematic"))
        itempool.append(world.create_item("Wood Freight Crate Schematic"))
        itempool.append(world.create_item("Crane Leg Schematic"))
        itempool.append(world.create_item("Support Pillar Stand Schematic"))
        itempool.append(world.create_item("Warehouse Ventilation Long Schematic"))
        itempool.append(world.create_item("Ship Light Schematic"))
        itempool.append(world.create_item("Warehouse Sign Schematic"))
        itempool.append(world.create_item("Office Table B Schematic"))
        itempool.append(world.create_item("Large Pipe Cap Schematic"))
        itempool.append(world.create_item("Bathroom Stall Door Schematic"))
        itempool.append(world.create_item("Totebot Head: Percussion, Schematic"))
        itempool.append(world.create_item("Long I-Beam Schematic"))
        itempool.append(world.create_item("Office Chair Schematic"))
        itempool.append(world.create_item("Sickle Down Billboard Schematic"))
        itempool.append(world.create_item("Packing Table Schematic"))
        itempool.append(world.create_item("Pipe Corner Schematic"))
        itempool.append(world.create_item("Net Frame Hatch Schematic"))
        itempool.append(world.create_item("Metal Storage Floor Schematic"))
        itempool.append(world.create_item("Square Window Schematic"))
        itempool.append(world.create_item("Large Pipe Long Schematic"))
        itempool.append(world.create_item("Crane Top Schematic"))
        itempool.append(world.create_item("U-Beam Schematic"))
        itempool.append(world.create_item("Small Rectangular Window Schematic"))
        itempool.append(world.create_item("Holder Support Leg Base Schematic"))
        itempool.append(world.create_item("Sunshake Vending Machine Schematic"))
        itempool.append(world.create_item("Calendar Schematic"))
        itempool.append(world.create_item("Generator A Schematic"))
        itempool.append(world.create_item("Warehouse Square Light Schematic"))
        itempool.append(world.create_item("Window With Blinds Schematic"))
        itempool.append(world.create_item("Ship Shelf Schematic"))
        itempool.append(world.create_item("Large Narrow Warehouser Ramp Schematic"))
        itempool.append(world.create_item("Industrial Beam Short Schematic"))
        itempool.append(world.create_item("Cement Mix Schematic"))
        itempool.append(world.create_item("Staircase Ramp Schematic"))
        itempool.append(world.create_item("Garment Box Common Schematic"))
        itempool.append(world.create_item("Giant Pipe Schematic"))
        itempool.append(world.create_item("Tubes Short Schematic"))
        itempool.append(world.create_item("Rounded Frame Corner Schematic"))
        itempool.append(world.create_item("Old Restroom Mirror Schematic"))
        itempool.append(world.create_item("Large Pipe Mount Schematic"))
        itempool.append(world.create_item("Metal Storage Ramp Schematic"))
        itempool.append(world.create_item("Ship Ceiling Ventilation Schematic"))
        itempool.append(world.create_item("Giant Pipe Holder Schematic"))
        itempool.append(world.create_item("Generator Tank Schematic"))
        itempool.append(world.create_item("Large Tank Schematic"))
        itempool.append(world.create_item("Sound Isolation Small Schematic"))
        itempool.append(world.create_item("Warehouse Spotlight Schematic"))
        itempool.append(world.create_item("Fuse Box Schematic"))
        itempool.append(world.create_item("Table Support Schematic"))
        itempool.append(world.create_item("Fan Base Schematic"))
        itempool.append(world.create_item("Metal Column Schematic"))
        itempool.append(world.create_item("Wood Stairs Schematic"))
        itempool.append(world.create_item("Wires Short Schematic"))
        itempool.append(world.create_item("Banner Holder Schematic"))
        itempool.append(world.create_item("Duct Join Schematic"))
        itempool.append(world.create_item("Concave Wedge Schematic"))
        itempool.append(world.create_item("Steel Support Bracket Schematic"))
        itempool.append(world.create_item("Holder Support Leg Schematic"))
        itempool.append(world.create_item("Construction Zone Sign Schematic"))
        itempool.append(world.create_item("Unfolded Grow Box Schematic"))
        itempool.append(world.create_item("Wrapping Roll Schematic"))
        itempool.append(world.create_item("Ventilation Frame Schematic"))
        itempool.append(world.create_item("Hay Bale Schematic"))
        itempool.append(world.create_item("Old Fruit Stand Schematic"))
        itempool.append(world.create_item("Large Rectangular Window Schematic"))
        itempool.append(world.create_item("Warehouse Ventilation Short Schematic"))
        itempool.append(world.create_item("Office Sign Schematic"))
        itempool.append(world.create_item("Big Pot Schematic"))
        itempool.append(world.create_item("Generator C Schematic"))
        itempool.append(world.create_item("Garmet Box Epic Schematic"))
        itempool.append(world.create_item("Wood Cable Spool Schematic"))
        itempool.append(world.create_item("Warehouse Fluorescent Light Schematic"))
        itempool.append(world.create_item("Road Sign Base Schematic"))
        itempool.append(world.create_item("Broken Clock Schematic"))
        itempool.append(world.create_item("Blueberry Juice Cylinder Schematic"))
        itempool.append(world.create_item("Beetroot Box Schematic"))
        itempool.append(world.create_item("Large Warehouse Ramp Schematic"))
        itempool.append(world.create_item("Generator Coil Segment Schematic"))
        itempool.append(world.create_item("Vegetable Box Schematic"))
        itempool.append(world.create_item("Baby Duck Statuette Schematic"))
        itempool.append(world.create_item("Scaffold Plastic Wall Schematic"))
        itempool.append(world.create_item("Frame Beam Short Schematic"))
        itempool.append(world.create_item("Giant Pipe Tee Schematic"))
        itempool.append(world.create_item("Staircase Short Railing Schematic"))
        itempool.append(world.create_item("Small Taperolls Schematic"))
        itempool.append(world.create_item("Generator Pipe Long Schematic"))
        itempool.append(world.create_item("Refined Matrixium Schematic"))
        itempool.append(world.create_item("Warehouse Spot Small Schematic"))
        itempool.append(world.create_item("Staircase Long Railing Schematic"))
        itempool.append(world.create_item("Generator Pipe Corner Schematic"))
        itempool.append(world.create_item("Large Pipe Short Schematic"))
        itempool.append(world.create_item("Oily Toilet Seat Schematic"))
        itempool.append(world.create_item("Generator Pipe Short Schematic"))
        itempool.append(world.create_item("Short I-Beam Schematic"))
        itempool.append(world.create_item("Scaffold Plank Schematic"))
        itempool.append(world.create_item("Utility Sign Schematic"))
        itempool.append(world.create_item("Tubes Join Schematic"))
        itempool.append(world.create_item("Small Potted Plant Schematic"))
        itempool.append(world.create_item("Unfolded Banana Box Schematic"))
        itempool.append(world.create_item("Farmer Target Schematic"))
        itempool.append(world.create_item("Fruit Box Schematic"))
        itempool.append(world.create_item("Orange Box Schematic"))
        itempool.append(world.create_item("Metal Window Schematic"))
        itempool.append(world.create_item("Generator B Schematic"))
        itempool.append(world.create_item("Wood Freight Shell Schematic"))
        itempool.append(world.create_item("Shelf Support Schematic"))
        itempool.append(world.create_item("Crane Panel Schematic"))
        itempool.append(world.create_item("Tubes Corner Schematic"))
        itempool.append(world.create_item("File Cabinet Schematic"))
        itempool.append(world.create_item("Encryptor Base Schematic"))
        itempool.append(world.create_item("Scaffold Ledger Schematic"))
        itempool.append(world.create_item("Metal Storage Corner A Schematic"))
        itempool.append(world.create_item("Crane Hook Schematic"))
        itempool.append(world.create_item("Giant Pipe Bracer Schematic"))
        itempool.append(world.create_item("Executive Office Chair Schematic"))
        itempool.append(world.create_item("Caution Sign Schematic"))
        itempool.append(world.create_item("Stand Support A Schematic"))
        itempool.append(world.create_item("Duct Short Schematic"))
        itempool.append(world.create_item("Warehouse Ventilation Corner Schematic"))
        itempool.append(world.create_item("Mattress Schematic"))
        itempool.append(world.create_item("Pipe Join Schematic"))
        itempool.append(world.create_item("Carpet Spool Holder Schematic"))
        itempool.append(world.create_item("Totebot Head: Synth, Schematic"))
        itempool.append(world.create_item("Tomato Juice Cylinder Schematic"))
        itempool.append(world.create_item("Refined Crystalium Schematic"))
        itempool.append(world.create_item("Packing Table Holder Schematic"))
        itempool.append(world.create_item("Storage Sign Schematic"))
        itempool.append(world.create_item("Staircase Banister Schematic"))
        itempool.append(world.create_item("Broken Microwave Schematic"))
        itempool.append(world.create_item("Welcome Sign Schematic"))
        itempool.append(world.create_item("Shack Awning Schematic"))
        itempool.append(world.create_item("Danger Sign Schematic"))
        itempool.append(world.create_item("Standard Box Schematic"))
        itempool.append(world.create_item("Crane Wheel Schematic"))
        itempool.append(world.create_item("Metal Storage Corner B Schematic"))
        itempool.append(world.create_item("Base Extension Schematic"))
        itempool.append(world.create_item("Tall Shelf Support Schematic"))
        itempool.append(world.create_item("Shelf Schematic"))
        itempool.append(world.create_item("Frame Beam Light Schematic"))
        itempool.append(world.create_item("Encryptor Base Plate Schematic"))
        itempool.append(world.create_item("Udder Decoration Schematic"))
        itempool.append(world.create_item("Do Not Enter Sign Schematic"))
        itempool.append(world.create_item("Satellite Reflector Disc Schematic"))
        itempool.append(world.create_item("Toilet Paper Schematic"))
        itempool.append(world.create_item("Packing Sign Schematic"))
        itempool.append(world.create_item("Tower Pole Schematic"))
        itempool.append(world.create_item("Potted Vine Plant Schematic"))
        itempool.append(world.create_item("Warehouse Wall Light Schematic"))
        itempool.append(world.create_item("Shack Light Schematic"))
        itempool.append(world.create_item("Crane Hook Block Schematic"))
        itempool.append(world.create_item("Metal Storage Handle Schematic"))
        itempool.append(world.create_item("Water Tank Schematic"))
        itempool.append(world.create_item("Scaffolding Step Schematic"))
        itempool.append(world.create_item("Large Metal Storage Lamp Schematic"))
        itempool.append(world.create_item("Paint Bucket Schematic"))
        itempool.append(world.create_item("Crane Cable Roll Schematic"))
        itempool.append(world.create_item("Small Steel Bracket Schematic"))
        itempool.append(world.create_item("Staircase Wedge Schematic"))
        itempool.append(world.create_item("Main Humidifier Schematic"))
        itempool.append(world.create_item("Concrete Block Mould Schematic"))
        itempool.append(world.create_item("Potted Blooming Cactus Schematic"))
        itempool.append(world.create_item("Potted Blue Flower Schematic"))
        itempool.append(world.create_item("Small Tank Schematic"))
        itempool.append(world.create_item("Shelf Pillar Schematic"))
        itempool.append(world.create_item("Handle Schematic"))
        itempool.append(world.create_item("Generator E Schematic"))
        itempool.append(world.create_item("Fan Blade Schematic"))
        itempool.append(world.create_item("Generator Pipe Four Way Schematic"))
        itempool.append(world.create_item("Wires Concave Bend Schematic"))
        itempool.append(world.create_item("Banner Schematic"))
        itempool.append(world.create_item("Onion Box Schematic"))
        itempool.append(world.create_item("Industrial Beam End Schematic"))
        itempool.append(world.create_item("Metal Support Schematic"))
        itempool.append(world.create_item("Unfolded Onion Box Schematic"))
        itempool.append(world.create_item("Mug Schematic"))
        itempool.append(world.create_item("Metal Storage Beam Schematic"))
        itempool.append(world.create_item("Nut Schematic"))
        itempool.append(world.create_item("Screw Schematic"))
        itempool.append(world.create_item("Mannequin Boot Schematic"))
        itempool.append(world.create_item("Falling Objects Sign Schematic"))
        itempool.append(world.create_item("Shack Half Wall Schematic"))
        itempool.append(world.create_item("Mannequin Hand Schematic"))
        itempool.append(world.create_item("Wooden Crate Schematic"))
        itempool.append(world.create_item("Slippery Surface Sign Schematic"))
        itempool.append(world.create_item("Kitchen Counter Schematic"))
        itempool.append(world.create_item("Duct End Schematic"))
        itempool.append(world.create_item("License Plate Schematic"))
        itempool.append(world.create_item("Pipe Short Schematic"))
        itempool.append(world.create_item("Traffic Sign Schematic"))
        itempool.append(world.create_item("Staircase Landing Schematic"))
        itempool.append(world.create_item("Maintenance Ship Door Schematic"))
        itempool.append(world.create_item("Tower Pole Top Schematic"))
        itempool.append(world.create_item("Open Sign Schematic"))
        itempool.append(world.create_item("Paper Stack Schematic"))
        itempool.append(world.create_item("Duct Holder Schematic"))
        itempool.append(world.create_item("Toilet Schematic"))
        itempool.append(world.create_item("Pillow Schematic"))
        itempool.append(world.create_item("Potted Seed Plant Schematic"))
        itempool.append(world.create_item("Barrier Stand Schematic"))
        itempool.append(world.create_item("Broken Concrete Medium Schematic"))
        itempool.append(world.create_item("Broken Concrete Small Schematic"))
        itempool.append(world.create_item("Locker Schematic"))
        itempool.append(world.create_item("Plant Container Schematic"))
        itempool.append(world.create_item("Industrial Beam Long Schematic"))
        itempool.append(world.create_item("Shack Shade Sails Schematic"))
        itempool.append(world.create_item("Cubicle Wall Schematic"))
        itempool.append(world.create_item("Plunger Schematic"))
        itempool.append(world.create_item("Farmbot Target Schematic"))
        itempool.append(world.create_item("Refined Lemonium Schematic"))
        itempool.append(world.create_item("Potted Cactus Schematic"))
        itempool.append(world.create_item("Metallic Tube Straight Schematic"))
        itempool.append(world.create_item("Produce Billboard Schematic"))
        itempool.append(world.create_item("Refined Nimbolium Schematic"))
        itempool.append(world.create_item("Frame Beam End Schematic"))
        itempool.append(world.create_item("Metallic Tube Bend Schematic"))
        itempool.append(world.create_item("Crane Body Schematic"))
        itempool.append(world.create_item("Pack Instructions Sign Schematic"))
        itempool.append(world.create_item("Staircase Step Schematic"))
        itempool.append(world.create_item("Warehouse Ventilation Tee Schematic"))
        itempool.append(world.create_item("Frame Beam Long Schematic"))
        itempool.append(world.create_item("Industrial Beam Crossing Schematic"))
        itempool.append(world.create_item("Fridge Schematic"))
        itempool.append(world.create_item("Metallic Tube Schematic"))
        itempool.append(world.create_item("Medium Tank Schematic"))
        itempool.append(world.create_item("Construction Pallet Schematic"))
        itempool.append(world.create_item("Stacked Crates Schematic"))
        itempool.append(world.create_item("Women Sign Schematic"))
        itempool.append(world.create_item("Recycling Bin Schematic"))
        itempool.append(world.create_item("Generator D Schematic"))
        itempool.append(world.create_item("Potted Plant Schematic"))
        itempool.append(world.create_item("Work Light Schematic"))
        itempool.append(world.create_item("Stand Support Base Schematic"))
        itempool.append(world.create_item("Generator Pipe Holder Schematic"))
        itempool.append(world.create_item("Holder Support Bend Schematic"))
        itempool.append(world.create_item("Reflector Antenna Schematic"))
        itempool.append(world.create_item("Warehouse Ventilation Drum Schematic"))
        itempool.append(world.create_item("Antenna Schematic"))
        itempool.append(world.create_item("Cucumber Box Schematic"))
        itempool.append(world.create_item("Stand Support Long Schematic"))
        itempool.append(world.create_item("Support Pillar Schematic"))
        itempool.append(world.create_item("I-Beam End Schematic"))
        itempool.append(world.create_item("Wood Box Schematic"))
        itempool.append(world.create_item("Wires Convex Bend Schematic"))
        itempool.append(world.create_item("Duct Corner Schematic"))
        itempool.append(world.create_item("Carrot Box Schematic"))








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