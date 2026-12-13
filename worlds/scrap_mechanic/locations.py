from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

if TYPE_CHECKING:
    from .world import ScrapMechanicWorld


LOCATION_NAME_TO_ID = {

    # Initial Locations
    "Build Scrap Gas Engine": 101,
    "Build Scrap Driver's Seat": 101,
    "Build Scrap Seat": 101,
    "Build Scrap Wheel": 101,
    "Build Bearing": 101,
    "Build Connect Tool": 101,
    "Build Switch": 101,
    "Build Gas": 101,
    "Build Portable Craftbot": 101,

    # Grow Lab Locations
    "Grow Lab Completion 1": 101,
    "Grow Lab Completion 2": 102,
    "Grow Lab Completion 3": 103,
    "Grow Lab Completion 4": 104,
    "Grow Lab Completion 5": 105,
    "Grow Lab Completion 6": 106,
    "Grow Lab Completion 7": 107,

    "Grow Lab Optional Chest 1": 171,
    "Grow Lab Optional Chest 2": 171,
    "Grow Lab Optional Chest 3": 171,
    "Grow Lab Optional Chest 4": 171,
    "Grow Lab Optional Chest 5": 171,
    "Grow Lab Optional Chest 6": 171,
    "Grow Lab Optional Chest 7": 171,

    # Plant Locations
    "Cotton Harvest": 221,
    "Pigment Flower Harvest": 222,
    "Potato Harvest": 223,
    "Tomato Harvest": 224,
    "Carrot Harvest": 225,
    "Redbeet Harvest": 226,
    "Banana Harvest": 227,
    "Chili Harvest": 228,
    "Blueberry Harvest": 229,
    "Orange Harvest": 230,
    "Broccoli Harvest": 231,
    "Pineapple Harvest": 232,

    # Quest Locations
    "Quest: Getting Started": 121,
    "Quest: The Mechanic Station": 122,
    "Quest: A Stranger in Need": 123,
    "Quest: Palette Cleanser": 124,
    "Quest: A Farmer's Side Hustle": 125,
    "Quest: Home is Where Your Couch is": 126,
    "Quest: Lost and Found": 127,
    "Quest: The Warehouse": 128,
    "Quest: Wonk-Y business": 129,
    "Quest: Where's the Fire?": 130,
    "Quest: Built to Last": 131,
    "Quest: Down Below": 132,
    "Quest: The Mining Hub": 133,
    "Quest: The Vault": 134,
    "Quest: Deep Pockets": 135,
    "Quest: Rock and Loaded": 135,

    "Quest: Mysterious Signal": 135,
    "Quest: The Stench": 135,
    "Quest: Explosive Truth": 135,
    "Quest: One Last Ride": 135,
    "Quest: The Gyro-Core": 135,

    # Supply Quests
    "Supply The Farmers Tomato": 161,
    "Supply The Farmers Carrot": 161,
    "Supply The Farmers Redbeet": 161,
    "Supply The Farmers Redbeet 2nd Batch": 161,
    "Supply The Farmers Banana": 161,
    "Supply The Farmers Banana 2nd Batch": 161,
    "Supply The Farmers Blueberry": 161,
    "Supply The Farmers Orange": 161,
    "Supply The Farmers Broccoli": 161,
    "Supply The Farmers Pineapple": 161,

    # Side Quests
    "Build: Your First Car": 164,
    "Build: Your Nice Car": 161,
    "Build: Your Work Car": 165,
    "Build: Cardboard Munchies": 162,
    "Build: Just a Bot in a Cage": 163,

    # Farmer Quests
    "Build: A Place to Dump Your Scrap": 161,
    "Build: Any Which Way But Home": 162,
    "Build: Bee Like Me": 163,
    "Build: Cageball Rock": 164,
    "Build: Every Bot Looks Like a Nail": 165,
    "Build: Heart Of Corn": 166,
    "Build: Home is Where the Woc Is": 166,
    "Build: Home is Where You Go to Bed": 166,
    "Build: Make Some Noise": 166,
    "Build: Now the Flowers Will Grow": 166,
    "Build: The Important Meal": 166,
    "Build: The Pop Don't Stop": 166,

    # Scrapper Quests
    "Build: Building Bridges": 161,
    "Build: If You Can't Take the Heat": 162,
    "Build: Itty Bitty Ditty": 163,
    "Build: Onwards and Upwards": 164,
    "Build: Round She Goes": 165,
    "Build: Timber!": 166,

    # Hostile Bots
    "Green Totebot Kill": 251,
    "Red Totebot Kill": 252,
    "Blue Totebot Kill": 253,
    "Yellow Totebot Kill": 254,
    "Haybot Kill": 255,
    "Blue Tapebot Kill": 256,
    "Red Tapebot Kill": 257,
    "Green Tapebot Kill": 258,
    "Yellow Tapebot Kill": 259,
    "Farmbot Kill": 260,
    "Cablebot Kill": 261,
    "Minerbot Kill": 262,

    # Trader Sanity
    "Trader Sanity 1": 171,
    "Trader Sanity 2": 171,
    "Trader Sanity 3": 171,
    "Trader Sanity 4": 171,
    "Trader Sanity 5": 171,
    "Trader Sanity 6": 171,
    "Trader Sanity 7": 171,
    "Trader Sanity 8": 171,
    "Trader Sanity 9": 171,
    "Trader Sanity 10": 171,
    "Trader Sanity 11": 171,
    "Trader Sanity 12": 171,
    "Trader Sanity 13": 171,
    "Trader Sanity 14": 171,
    "Trader Sanity 15": 171,
    "Trader Sanity 16": 171,

    # Mining Hub Sanity
    "Mining Hub Sanity 1": 171,
    "Mining Hub Sanity 2": 171,
    "Mining Hub Sanity 3": 171,
    "Mining Hub Sanity 4": 171,
    "Mining Hub Sanity 5": 171,
    "Mining Hub Sanity 6": 171,
    "Mining Hub Sanity 7": 171,
    "Mining Hub Sanity 8": 171,
    "Mining Hub Sanity 9": 171,
    "Mining Hub Sanity 10": 171,
    "Mining Hub Sanity 11": 171,
    "Mining Hub Sanity 12": 171,
    "Mining Hub Sanity 13": 171,
    "Mining Hub Sanity 14": 171,
    "Mining Hub Sanity 15": 171,
    "Mining Hub Sanity 16": 171,
    "Mining Hub Sanity 17": 171,
    "Mining Hub Sanity 18": 171,
    "Mining Hub Sanity 19": 171,
    "Mining Hub Sanity 20": 171,
    "Mining Hub Sanity 21": 171,
    "Mining Hub Sanity 22": 171,
    "Mining Hub Sanity 23": 171,
    "Mining Hub Sanity 24": 171,
    "Mining Hub Sanity 25": 171,
    "Mining Hub Sanity 26": 171,

    # Garment Sanity
    "Garment Sanity 1": 321,
    "Garment Sanity 2": 321,
    "Garment Sanity 3": 321,
    "Garment Sanity 4": 321,
    "Garment Sanity 5": 321,
    "Garment Sanity 6": 321,
    "Garment Sanity 7": 321,
    "Garment Sanity 8": 321,
    "Garment Sanity 9": 321,
    "Garment Sanity 10": 321,
    "Garment Sanity 11": 321,
    "Garment Sanity 12": 321,
    "Garment Sanity 13": 321,
    "Garment Sanity 14": 321,
    "Garment Sanity 15": 321,
    "Garment Sanity 16": 321,
    "Garment Sanity 17": 321,
    "Garment Sanity 18": 321,
    "Garment Sanity 19": 321,
    "Garment Sanity 20": 321,
    "Garment Sanity 21": 321,
    "Garment Sanity 22": 321,
    "Garment Sanity 23": 321,
    "Garment Sanity 24": 321,
    "Garment Sanity 25": 321,
    "Garment Sanity 26": 321,
    "Garment Sanity 27": 321,
    "Garment Sanity 28": 321,
    "Garment Sanity 29": 321,
    "Garment Sanity 30": 321,

    # Initial Schematic Locations
    "Build: Connect Tool": 11,
    "Build: Paint Tool": 12,
    "Build: Weld Tool": 13,
    "Build: Cardboard Block": 16,
    "Build: Wood Block Level 1": 17,
    "Build: Wood Block Level 2": 18,
    "Build: Metal Block Level 1": 19,
    "Build: Metal Block Level 2": 20,
    "Build: Sand Block": 21,
    "Build: Concrete Block Level 1": 22,
    "Build: Concrete Block Level 2": 23,
    "Build: Glass Block": 24,
    "Build: Bearing": 25,
    "Build: Switch": 26,
    "Build: Button": 27,
    "Build: Sport Suspension": 28,
    "Build: Off-Road Suspension": 29,
    "Build: Gas Engine": 30,
    "Build: Driver's Seat": 31,
    "Build: Seat": 32,
    "Build: Controller": 33,
    "Build: Small Digital Sign": 34,
    "Build: Medium Digital Sign": 35,
    "Build: Large Digital Sign": 36,
    "Build: Radio": 37,
    "Build: Horn": 38,
    "Build: Scrap Chest": 39,
    "Build: Small Chest": 40,
    "Build: Vacuum Pump": 41,
    "Build: Vacuum Pipe": 42,
    "Build: Vacuum Pipe Corner": 43,
    "Build: Vacuum Pipe T": 44,
    "Build: Water Bucket": 45,
    "Build: Soil Bag": 46,
    "Build: Water": 47,
    "Build: Chemical": 48,
    "Build: Crude Oil": 49,
    "Build: Gasoline": 50,
    "Build: Glue": 51,
    "Build: Paint Ammo": 52,
    "Build: Ember": 53,
    "Build: Wheel": 54,
    "Build: Big Wheel": 55,
    "Build: Beacon": 56,
    "Build: Portable Craftbot": 57,
    "Build: Headlight": 58,
    "Build: Solid Net Block": 59,
    "Build: Small Pipe Short": 60,
    "Build: Small Pipe Long": 61,
    "Build: Small Pipe Bend": 62,
    "Build: Small Pipe Tee": 63,
    "Build: Small Pipe Corner": 64,
    "Build: Small Pipe Four Way": 65,
    "Build: Small Pipe Four Way Tee": 66,
    "Build: Small Pipe Five Way": 67,
    "Build: Small Pipe Six Way": 68,
    "Build: Large Windshield": 69,
    "Build: Small Windshield": 70,

    # Schematic Boxes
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
    "Concrete Small Barrier Schematic": 171,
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
    "Scrap Cube Schematic": 171,
    "Warehouse Ventilation Mount": 171,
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
    "Garmet Box: Rare, Schematic": 171,  # This real?
    "Fresh Neon Sign Schematic": 171,
    "Concrete Pillar Schematic": 171,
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
    "Refined Coralium Schematic": 171,  # Really?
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
    "Scrap Beam Schematic": 171,
    "Generator A Schematic": 171,
    "Scrap Canister Frame Schematic": 171,
    "Warehouse Square Light Schematic": 171,
    "Window With Blinds Schematic": 171,
    "Ship Shelf Schematic": 171,
    "Large Narrow Warehouser Ramp Schematic": 171,
    "Industrial Beam Short Schematic": 171,
    "Cement Mix Schematic": 171,
    "Staircase Ramp Schematic": 171,
    "Garment Box Common Schematic": 171,  # I don't think so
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
    "Scrap Stair Schematic": 171,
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
    "Garmet Box Epic Schematic": 171,  # Another probably not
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
    "Refined Matrixium Schematic": 171,  # Really?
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
    "Concrete Small Foundation Schematic": 171,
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
    "Refined Crystalium Schematic": 171,  # Another Refined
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
    "Concrete Big Foundation Schematic": 171,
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
    "Concrete Big Barrier Schematic": 171,
    "Potted Vine Plant Schematic": 171,
    "Scrap Barrier Schematic": 171,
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
    "Refined Lemonium Schematic": 171,  # Huh, not sure from schematic box
    "Potted Cactus Schematic": 171,
    "Metallic Tube Straight Schematic": 171,
    "Produce Billboard Schematic": 171,
    "Refined Nimbolium Schematic": 171,  # Huh, not sure from schematic box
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

}



class ScrapMechanicLocation(Location):
    game = "Scrap Mechanic"


# Helper that helps later
def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

# Creates all locations above
def create_all_locations(world: ScrapMechanicWorld) -> None:
    create_regular_locations(world)

def create_regular_locations(world: ScrapMechanicWorld) -> None:

    ship = world.get_region("Crashed Ship")
    mechanic_station = world.get_region("Mechanic Station")
    basicfarm = world.get_region("Basic Farm")
    goodfarm = world.get_region("Good Farm")
    startingvehicle = world.get_region("Starting Vehicle")
    basicvehicle = world.get_region("Basic Vehicle")
    goodvechicle = world.get_region("Good Vehicle")
    earlytrader = world.get_region("Early Trader")
    trader = world.get_region("Trader")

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


    ship_locations = get_location_names_with_ids([
        "Build Scrap Gas Engine",
        "Build Scrap Driver's Seat",
        "Build Scrap Seat",
        "Build Scrap Wheel",
        "Build Bearing",
        "Build Connect Tool",
        "Build Switch",
        "Build Gas",
        "Build Portable Craftbot",
    ])
    ship.add_locations(ship_locations, ScrapMechanicLocation)



    if world.options.GrowlabExtra:
        if world.options.GrowlabAmount >= 1:
            growlab_1_locations = get_location_names_with_ids(["Grow Lab Completion 1", "Grow Lab Optional Chest 1"])
            world.get_region("Grow Lab 1").add_locations(growlab_1_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 2:
            growlab_2_locations = get_location_names_with_ids(["Grow Lab Completion 2", "Grow Lab Optional Chest 2"])
            world.get_region("Grow Lab 2").add_locations(growlab_2_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 3:
            growlab_3_locations = get_location_names_with_ids(["Grow Lab Completion 3", "Grow Lab Optional Chest 3"])
            world.get_region("Grow Lab 3").add_locations(growlab_3_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 4:
            growlab_4_locations = get_location_names_with_ids(["Grow Lab Completion 4", "Grow Lab Optional Chest 4"])
            world.get_region("Grow Lab 4").add_locations(growlab_4_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 5:
            growlab_5_locations = get_location_names_with_ids(["Grow Lab Completion 5", "Grow Lab Optional Chest 5"])
            world.get_region("Grow Lab 5").add_locations(growlab_5_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 6:
            growlab_6_locations = get_location_names_with_ids(["Grow Lab Completion 6", "Grow Lab Optional Chest 6"])
            world.get_region("Grow Lab 6").add_locations(growlab_6_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount == 7:
            growlab_7_locations = get_location_names_with_ids(["Grow Lab Completion 7", "Grow Lab Optional Chest 7"])
            world.get_region("Grow Lab 7").add_locations(growlab_7_locations, ScrapMechanicLocation)
    else:
        if world.options.GrowlabAmount >= 1:
            growlab_1_locations = get_location_names_with_ids(["Grow Lab Completion 1"])
            world.get_region("Grow Lab 1").add_locations(growlab_1_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 2:
            growlab_2_locations = get_location_names_with_ids(["Grow Lab Completion 2"])
            world.get_region("Grow Lab 2").add_locations(growlab_2_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 3:
            growlab_3_locations = get_location_names_with_ids(["Grow Lab Completion 3"])
            world.get_region("Grow Lab 3").add_locations(growlab_3_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 4:
            growlab_4_locations = get_location_names_with_ids(["Grow Lab Completion 4"])
            world.get_region("Grow Lab 4").add_locations(growlab_4_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 5:
            growlab_5_locations = get_location_names_with_ids(["Grow Lab Completion 5"])
            world.get_region("Grow Lab 5").add_locations(growlab_5_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount >= 6:
            growlab_6_locations = get_location_names_with_ids(["Grow Lab Completion 6"])
            world.get_region("Grow Lab 6").add_locations(growlab_6_locations, ScrapMechanicLocation)

        elif world.options.GrowlabAmount == 7:
            growlab_7_locations = get_location_names_with_ids(["Grow Lab Completion 7"])
            world.get_region("Grow Lab 7").add_locations(growlab_7_locations, ScrapMechanicLocation)


    if world.options.RandomizePlantUnlocks:
        cotton = world.get_region("Harvest Cotton")
        pigment = world.get_region("Harvest Pigment Flowers")
        potato = world.get_region("Harvest Potatoes")
        chili = world.get_region("Harvest Chilies")

        tomato = world.get_region("Package Tomatoes")
        carrot = world.get_region("Package Carrots")
        redbeet = world.get_region("Package Redbeets")
        banana = world.get_region("Package Bananas")
        blueberry = world.get_region("Package Blueberries")
        orange = world.get_region("Package Oranges")
        broccoli = world.get_region("Package Broccoli")
        pineapple = world.get_region("Package Pineapples")

        cottonplant_locations = get_location_names_with_ids(["Cotton Harvest"])
        pigmentflowerplant_locations = get_location_names_with_ids(["Pigment Flower Harvest"])
        potatoplant_locations = get_location_names_with_ids(["Potato Harvest"])
        tomatoplant_locations = get_location_names_with_ids(["Tomato Harvest"])
        carrotplant_locations = get_location_names_with_ids(["Carrot Harvest"])
        redbeetplant_locations = get_location_names_with_ids(["Redbeet Harvest"])
        bananaplant_locations = get_location_names_with_ids(["Banana Harvest"])
        chiliplant_locations = get_location_names_with_ids(["Chili Harvest"])
        blueberryplant_locations = get_location_names_with_ids(["Blueberry Harvest"])
        orangeplant_locations = get_location_names_with_ids(["Orange Harvest"])
        broccoliplant_locations = get_location_names_with_ids(["Broccoli Harvest"])
        pineappleplant_locations = get_location_names_with_ids(["Pineapple Harvest"])

        cotton.add_locations(cottonplant_locations, ScrapMechanicLocation)
        pigment.add_locations(pigmentflowerplant_locations, ScrapMechanicLocation)
        potato.add_locations(potatoplant_locations, ScrapMechanicLocation)
        tomato.add_locations(tomatoplant_locations, ScrapMechanicLocation)
        carrot.add_locations(carrotplant_locations, ScrapMechanicLocation)
        redbeet.add_locations(redbeetplant_locations, ScrapMechanicLocation)
        banana.add_locations(bananaplant_locations, ScrapMechanicLocation)
        chili.add_locations(chiliplant_locations, ScrapMechanicLocation)
        blueberry.add_locations(blueberryplant_locations, ScrapMechanicLocation)
        orange.add_locations(orangeplant_locations, ScrapMechanicLocation)
        broccoli.add_locations(broccoliplant_locations, ScrapMechanicLocation)
        pineapple.add_locations(pineappleplant_locations, ScrapMechanicLocation)


    if world.options.MainQuestSanity == 2:
        quest1 = world.get_region("Main Quest 1")
        quest2 = world.get_region("Main Quest 2")
        quest3 = world.get_region("Main Quest 3")
        quest4 = world.get_region("Main Quest 4")
        quest5 = world.get_region("Main Quest 5")
        quest6 = world.get_region("Main Quest 6")
        quest7 = world.get_region("Main Quest 7")
        quest8 = world.get_region("Main Quest 8")
        quest9 = world.get_region("Main Quest 9")
        quest10 = world.get_region("Main Quest 10")
        quest11 = world.get_region("Main Quest 11")
        quest12 = world.get_region("Main Quest 12")
        quest13 = world.get_region("Main Quest 13")
        quest14 = world.get_region("Main Quest 14")

        ship_locations = get_location_names_with_ids(["Quest: Getting Started"])
        quest1_locations = get_location_names_with_ids(["Quest: The Mechanic Station", "Quest: A Stranger in Need"])
        quest2_locations = get_location_names_with_ids(["Quest: Palette Cleanser"])
        quest3_locations = get_location_names_with_ids(["Quest: A Farmer's Side Hustle", "Quest: Home is Where Your Couch is", "Quest: Lost and Found"])
        quest4_locations = get_location_names_with_ids(["Quest: The Warehouse", "Quest: Wonk-Y business", "Quest: Where's the Fire?"])
        quest5_locations = get_location_names_with_ids(["Quest: Built to Last"])
        quest6_locations = get_location_names_with_ids(["Quest: Down Below"])
        quest7_locations = get_location_names_with_ids(["Quest: The Mining Hub"])
        quest8_locations = get_location_names_with_ids(["Quest: The Vault"])
        quest9_locations = get_location_names_with_ids(["Quest: Deep Pockets"])
        quest10_locations = get_location_names_with_ids(["Quest: Mysterious Signal"])
        quest11_locations = get_location_names_with_ids(["Quest: The Stench"])
        quest12_locations = get_location_names_with_ids(["Quest: Explosive Truth"])
        quest13_locations = get_location_names_with_ids(["Quest: One Last Ride"])
        quest14_locations = get_location_names_with_ids(["Quest: The Gyro-Core"])

        ship.add_locations(ship_locations, ScrapMechanicLocation)
        quest1.add_locations(quest1_locations, ScrapMechanicLocation)
        quest2.add_locations(quest2_locations, ScrapMechanicLocation)
        quest3.add_locations(quest3_locations, ScrapMechanicLocation)
        quest4.add_locations(quest4_locations, ScrapMechanicLocation)
        quest5.add_locations(quest5_locations, ScrapMechanicLocation)
        quest6.add_locations(quest6_locations, ScrapMechanicLocation)
        quest7.add_locations(quest7_locations, ScrapMechanicLocation)
        quest8.add_locations(quest8_locations, ScrapMechanicLocation)
        quest9.add_locations(quest9_locations, ScrapMechanicLocation)
        quest10.add_locations(quest10_locations, ScrapMechanicLocation)
        quest11.add_locations(quest11_locations, ScrapMechanicLocation)
        quest12.add_locations(quest12_locations, ScrapMechanicLocation)
        quest13.add_locations(quest13_locations, ScrapMechanicLocation)
        quest14.add_locations(quest14_locations, ScrapMechanicLocation)


    if world.options.SupplyQuestSanity == 2:
        easysupply = world.get_region("Easy Supply Quest")
        hardsupply = world.get_region("Hard Supply Quest")

        easysupply_locations = get_location_names_with_ids([
            "Supply The Farmers Tomato"
            "Supply The Farmers Carrot"
            "Supply The Farmers Redbeet"
        ])
        easysupply.add_locations(easysupply_locations, ScrapMechanicLocation)

        hardsupply_locations = get_location_names_with_ids([
            "Supply The Farmers Banana"
            "Supply The Farmers Blueberry"
            "Supply The Farmers Orange"
            "Supply The Farmers Broccoli"
            "Supply The Farmers Pineapple"
            "Supply The Farmers Redbeet 2nd Batch"
            "Supply The Farmers Banana 2nd Batch"
        ])
        hardsupply.add_locations(hardsupply_locations, ScrapMechanicLocation)


    if world.options.SideQuestSanity:
        sidequests = world.get_region("Side Quests")

        sidequests_locations = get_location_names_with_ids([
            "Build: Your First Car"
            "Build: Your Nice Car"
            "Build: Your Work Car"
            "Build: Cardboard Munchies"
            "Build: Just a Bot in a Cage"
        ])
        sidequests.add_locations(sidequests_locations, ScrapMechanicLocation)


    if world.options.FarmerQuestSanity:
        farmquest = world.get_region("Farmer Quests")

        farmquest_locations = get_location_names_with_ids([
            "Build: A Place to Dump Your Scrap"
            "Build: Any Which Way But Home"
            "Build: Bee Like Me"
            "Build: Cageball Rock"
            "Build: Every Bot Looks Like a Nail"
            "Build: Heart Of Corn"
            "Build: Home is Where the Woc Is"
            "Build: Home is Where You Go to Bed"
            "Build: Make Some Noise"
            "Build: Now the Flowers Will Grow"
            "Build: The Important Meal"
            "Build: The Pop Don't Stop"
        ])
        farmquest.add_locations(farmquest_locations, ScrapMechanicLocation)


    if world.options.ScrapperQuestSanity:
        scrapperquest = world.get_region("Scrapper Quests")

        scrapperquest_locations = get_location_names_with_ids([
            "Build: Building Bridges",
            "Build: If You Can't Take the Heat",
            "Build: Itty Bitty Ditty",
            "Build: Onwards and Upwards",
            "Build: Round She Goes",
            "Build: Timber",
        ])
        scrapperquest.add_locations(scrapperquest_locations, ScrapMechanicLocation)


    if world.options.BadBotSanity:
        earlybots = world.get_region("Early Bots")
        totebots = world.get_region("Totebots")
        tapebots = world.get_region("Tapebots")
        farmbot = world.get_region("Farmbot")
        undergroundbots = world.get_region("Under Ground Bots")

        earlybots_locations = get_location_names_with_ids([
            "Green Totebot Kill",
            "Haybot Kill",
            "Blue Totebot Kill",
        ])
        earlybots.add_locations(earlybots_locations, ScrapMechanicLocation)

        totebots_locations = get_location_names_with_ids([
            "Red Totebot Kill",
            "Yellow Totebot Kill",
        ])
        totebots.add_locations(totebots_locations, ScrapMechanicLocation)

        tapebots_locations = get_location_names_with_ids([
            "Blue Tapebot Kill",
            "Red Tapebot Kill",
            "Green Tapebot Kill",
            "Yellow Tapebot Kill",
        ])
        tapebots.add_locations(tapebots_locations, ScrapMechanicLocation)

        farmbot_locations = get_location_names_with_ids([
            "Farmbot Kill",
        ])
        farmbot.add_locations(farmbot_locations, ScrapMechanicLocation)

        undergroundbots_locations = get_location_names_with_ids([
            "Cablebot Kill",
            "Minerbot Kill",
        ])
        undergroundbots.add_locations(undergroundbots_locations, ScrapMechanicLocation)


    if world.options.TraderSanity == 2:
        tradefarmers = world.get_region("Trade Farmers")
        tradefarmers_locations = get_location_names_with_ids([
            "Trader Sanity 1",
            "Trader Sanity 2",
            "Trader Sanity 3",
            "Trader Sanity 4",
            "Trader Sanity 5",
            "Trader Sanity 6",
            "Trader Sanity 7",
            "Trader Sanity 8",
            "Trader Sanity 9",
            "Trader Sanity 10",
            "Trader Sanity 11",
            "Trader Sanity 12",
            "Trader Sanity 13",
            "Trader Sanity 14",
            "Trader Sanity 15",
            "Trader Sanity 16",
        ])
        tradefarmers.add_locations(tradefarmers_locations, ScrapMechanicLocation)


    if world.options.MineSanity == 2:
        mining = world.get_region("Mining")
        mining_locations = get_location_names_with_ids([
            "Mining Hub Sanity 1",
            "Mining Hub Sanity 2",
            "Mining Hub Sanity 3",
            "Mining Hub Sanity 4",
            "Mining Hub Sanity 5",
            "Mining Hub Sanity 6",
            "Mining Hub Sanity 7",
            "Mining Hub Sanity 8",
            "Mining Hub Sanity 9",
            "Mining Hub Sanity 10",
            "Mining Hub Sanity 11",
            "Mining Hub Sanity 12",
            "Mining Hub Sanity 13",
            "Mining Hub Sanity 14",
            "Mining Hub Sanity 15",
            "Mining Hub Sanity 16",
            "Mining Hub Sanity 17",
            "Mining Hub Sanity 18",
            "Mining Hub Sanity 19",
            "Mining Hub Sanity 20",
            "Mining Hub Sanity 21",
            "Mining Hub Sanity 22",
            "Mining Hub Sanity 23",
            "Mining Hub Sanity 24",
            "Mining Hub Sanity 25",
            "Mining Hub Sanity 26",
        ])
        mining.add_locations(mining_locations, ScrapMechanicLocation)


    if world.options.GarmentSanity >= 1:
        for i in range(1, world.options.GarmentSanity + 1):
            if i == 30:
                dressbot_locations_final = get_location_names_with_ids(["Garment Sanity 30"])

                dressbot.add_locations(dressbot_locations_final, ScrapMechanicLocation)
                break

            dressbot_locations = get_location_names_with_ids([f"Garment Sanity {i}"])

            dressbot.add_locations(dressbot_locations, ScrapMechanicLocation)


    if world.options.InitialSchematics:
        initialschem = world.get_region("Initial Schematics")

        initialschem_locations = get_location_names_with_ids([
            "Build: Connect Tool",
            "Build: Paint Tool",
            "Build: Weld Tool",
            "Build: Cardboard Block",
            "Build: Wood Block Level 1",
            "Build: Wood Block Level 2",
            "Build: Metal Block Level 1",
            "Build: Metal Block Level 2",
            "Build: Sand Block",
            "Build: Concrete Block Level 1",
            "Build: Concrete Block Level 2",
            "Build: Glass Block",
            "Build: Bearing",
            "Build: Switch",
            "Build: Button",
            "Build: Sport Suspension",
            "Build: Off-Road Suspension",
            "Build: Gas Engine",
            "Build: Driver's Seat",
            "Build: Seat",
            "Build: Controller",
            "Build: Small Digital Sign",
            "Build: Medium Digital Sign",
            "Build: Large Digital Sign",
            "Build: Radio",
            "Build: Horn",
            "Build: Scrap Chest",
            "Build: Small Chest",
            "Build: Vacuum Pump",
            "Build: Vacuum Pipe",
            "Build: Vacuum Pipe Corner",
            "Build: Vacuum Pipe T",
            "Build: Water Bucket",
            "Build: Soil Bag",
            "Build: Water",
            "Build: Chemical",
            "Build: Crude Oil",
            "Build: Gasoline",
            "Build: Glue",
            "Build: Paint Ammo",
            "Build: Ember",
            "Build: Wheel",
            "Build: Big Wheel",
            "Build: Beacon",
            "Build: Portable Craftbot",
            "Build: Headlight",
            "Build: Solid Net Block",
            "Build: Small Pipe Short",
            "Build: Small Pipe Long",
            "Build: Small Pipe Bend",
            "Build: Small Pipe Tee",
            "Build: Small Pipe Corner",
            "Build: Small Pipe Four Way",
            "Build: Small Pipe Four Way Tee",
            "Build: Small Pipe Five Way",
            "Build: Small Pipe Six Way",
            "Build: Large Windshield",
            "Build: Small Windshield",
        ])
        initialschem.add_locations(initialschem_locations, ScrapMechanicLocation)

    if world.options.SchematicBoxes:
        schematicboxes = world.get_region("Schematic Boxes")

        schematicboxes_locations = get_location_names_with_ids([
            "Steel Pallet Schematic",
            "Duct Long Schematic",
            "Industrial Beam Four Way Schematic",
            "Small Narrow Warehouse Ramp Schematic",
            "Valve Schematic",
            "Wires Long Schematic",
            "Stop Sign Schematic",
            "Giant Pipe Glass Long Schematic",
            "Pipe Long Schematic",
            "Berry BillBoard Schematic",
            "Large Pipe Join Schematic",
            "Scaffold Frame Schematic",
            "Ventilation Grid Schematic",
            "Water Dispenser Schematic",
            "Shack Roof Schematic",
            "Concrete Small Barrier Schematic",
            "Mop Set Schematic",
            "Carpet Roll Schematic",
            "Window Schematic",
            "Warehouse Sink Schematic",
            "Encryptor Holder Schematic",
            "Broken Concrete Large Schematic",
            "Open Plant Container Schematic",
            "Warehouse Crate Schematic",
            "Stand Support Center Schematic",
            "Window With Curtains Schematic",
            "Air Conditioner Schematic",
            "Grass Container Schematic",
            "Beware Farmbots Sign Schematic",
            "Large Support Structure Schematic",
            "Totebot Head: Bass, Schematic",
            "Warehouse Wide Spotlight Schematic",
            "Giant Pipe Glass Corner Schematic",
            "Large Pipe Corner Schematic",
            "Frame Beam Corner Schematic",
            "Banana Box Schematic",
            "Ship Blinds Schematic",
            "Office Table A Schematic",
            "Exit Sign Schematic",
            "Generator Pipe Tee Schematic",
            "Hollow Concrete Schematic",
            "Totebot Head: Blip, Schematic",
            "Satellite Dish Schematic",
            "Stand Support Schematic",
            "Packing Lamp Schematic",
            "I-Beam Holder Schematic",
            "Staircase Baluster Schematic",
            "Traffic Cone Schematic",
            "Office Chair Base Schematic",
            "Scrap Cube Schematic",
            "Warehouse Ventilation Mount",
            "Large Taperoll Schematic",
            "Hard Work Sign Schematic",
            "Man Sign Schematic",
            "Net Fence Schematic",
            "Sale Sign Schematic",
            "Herbs Pot Schematic",
            "Generator Coil Corner Schematic",
            "Cup Holder Schematic",
            "Haystack Schematic",
            "Scaffold Pallet Ramp Schematic",
            "Garmet Box: Rare, Schematic",
            "Fresh Neon Sign Schematic",
            "Concrete Pillar Schematic",
            "Crane Loading Floor Schematic",
            "Staircase Railing Join Schematic",
            "Small Support Structure Schematic",
            "Shack Wall Schematic",
            "Tubes Long Schematic",
            "Elevator Sign Schematic",
            "Metal Storage Corner C Schematic",
            "Warehouse Brick Lamp Schematic",
            "Skull Sign Schematic",
            "I-Beam Corner Schematic",
            "Cash Register Schematic",
            "Net Frame Schematic",
            "Large Pipe Extension Schematic",
            "Wires Bend Schematic",
            "Executive Office Chair Foot Schematic",
            "Support Structure Schematic",
            "Trigger Frame Schematic",
            "Corner Brace Schematic",
            "Arrow Sign Schematic",
            "Power Generator Side Schematic",
            "Industrial Beam Corner Schematic",
            "Encryptor Frame Beam Schematic",
            "Small Warehouse Ramp Schematic",
            "Encryptor Frame Top Schematic",
            "Office Table Leg Schematic",
            "Bathtub Schematic",
            "Sink Schematic",
            "Power Station Schematic",
            "Large Pipe Compressor Schematic",
            "Fan Blade Cap Schematic",
            "Giant Pipe Corner Schematic",
            "Industrial Beam Corner Bend Schematic",
            "Refined Coralium Schematic",
            "Sound Isolation Large Schematic",
            "Metal Storage Support Schematic",
            "Wood Freight Crate Schematic",
            "Crane Leg Schematic",
            "Support Pillar Stand Schematic",
            "Warehouse Ventilation Long Schematic",
            "Ship Light Schematic",
            "Warehouse Sign Schematic",
            "Office Table B Schematic",
            "Large Pipe Cap Schematic",
            "Bathroom Stall Door Schematic",
            "Totebot Head: Percussion, Schematic",
            "Long I-Beam Schematic",
            "Office Chair Schematic",
            "Sickle Down Billboard Schematic",
            "Packing Table Schematic",
            "Pipe Corner Schematic",
            "Net Frame Hatch Schematic",
            "Metal Storage Floor Schematic",
            "Square Window Schematic",
            "Large Pipe Long Schematic",
            "Crane Top Schematic",
            "U-Beam Schematic",
            "Small Rectangular Window Schematic",
            "Holder Support Leg Base Schematic",
            "Sunshake Vending Machine Schematic",
            "Calendar Schematic",
            "Scrap Beam Schematic",
            "Generator A Schematic",
            "Scrap Canister Frame Schematic",
            "Warehouse Square Light Schematic",
            "Window With Blinds Schematic",
            "Ship Shelf Schematic",
            "Large Narrow Warehouser Ramp Schematic",
            "Industrial Beam Short Schematic",
            "Cement Mix Schematic",
            "Staircase Ramp Schematic",
            "Garment Box Common Schematic",
            "Giant Pipe Schematic",
            "Tubes Short Schematic",
            "Rounded Frame Corner Schematic",
            "Old Restroom Mirror Schematic",
            "Large Pipe Mount Schematic",
            "Metal Storage Ramp Schematic",
            "Ship Ceiling Ventilation Schematic",
            "Giant Pipe Holder Schematic",
            "Generator Tank Schematic",
            "Large Tank Schematic",
            "Sound Isolation Small Schematic",
            "Warehouse Spotlight Schematic",
            "Fuse Box Schematic",
            "Scrap Stair Schematic",
            "Table Support Schematic",
            "Fan Base Schematic",
            "Metal Column Schematic",
            "Wood Stairs Schematic",
            "Wires Short Schematic",
            "Banner Holder Schematic",
            "Duct Join Schematic",
            "Concave Wedge Schematic",
            "Steel Support Bracket Schematic",
            "Holder Support Leg Schematic",
            "Construction Zone Sign Schematic",
            "Unfolded Grow Box Schematic",
            "Wrapping Roll Schematic",
            "Ventilation Frame Schematic",
            "Hay Bale Schematic",
            "Old Fruit Stand Schematic",
            "Large Rectangular Window Schematic",
            "Warehouse Ventilation Short Schematic",
            "Office Sign Schematic",
            "Big Pot Schematic",
            "Generator C Schematic",
            "Garmet Box Epic Schematic",
            "Wood Cable Spool Schematic",
            "Warehouse Fluorescent Light Schematic",
            "Road Sign Base Schematic",
            "Broken Clock Schematic",
            "Blueberry Juice Cylinder Schematic",
            "Beetroot Box Schematic",
            "Large Warehouse Ramp Schematic",
            "Generator Coil Segment Schematic",
            "Vegetable Box Schematic",
            "Baby Duck Statuette Schematic",
            "Scaffold Plastic Wall Schematic",
            "Frame Beam Short Schematic",
            "Giant Pipe Tee Schematic",
            "Staircase Short Railing Schematic",
            "Small Taperolls Schematic",
            "Generator Pipe Long Schematic",
            "Refined Matrixium Schematic",
            "Warehouse Spot Small Schematic",
            "Staircase Long Railing Schematic",
            "Generator Pipe Corner Schematic",
            "Large Pipe Short Schematic",
            "Oily Toilet Seat Schematic",
            "Generator Pipe Short Schematic",
            "Short I-Beam Schematic",
            "Scaffold Plank Schematic",
            "Utility Sign Schematic",
            "Tubes Join Schematic",
            "Small Potted Plant Schematic",
            "Unfolded Banana Box Schematic",
            "Farmer Target Schematic",
            "Fruit Box Schematic",
            "Concrete Small Foundation Schematic",
            "Orange Box Schematic",
            "Metal Window Schematic",
            "Generator B Schematic",
            "Wood Freight Shell Schematic",
            "Shelf Support Schematic",
            "Crane Panel Schematic",
            "Tubes Corner Schematic",
            "File Cabinet Schematic",
            "Encryptor Base Schematic",
            "Scaffold Ledger Schematic",
            "Metal Storage Corner A Schematic",
            "Crane Hook Schematic",
            "Giant Pipe Bracer Schematic",
            "Executive Office Chair Schematic",
            "Caution Sign Schematic",
            "Stand Support A Schematic",
            "Duct Short Schematic",
            "Warehouse Ventilation Corner Schematic",
            "Mattress Schematic",
            "Pipe Join Schematic",
            "Carpet Spool Holder Schematic",
            "Totebot Head: Synth, Schematic",
            "Tomato Juice Cylinder Schematic",
            "Refined Crystalium Schematic",
            "Packing Table Holder Schematic",
            "Storage Sign Schematic",
            "Staircase Banister Schematic",
            "Broken Microwave Schematic",
            "Welcome Sign Schematic",
            "Shack Awning Schematic",
            "Danger Sign Schematic",
            "Standard Box Schematic",
            "Crane Wheel Schematic",
            "Metal Storage Corner B Schematic",
            "Concrete Big Foundation Schematic",
            "Base Extension Schematic",
            "Tall Shelf Support Schematic",
            "Shelf Schematic",
            "Frame Beam Light Schematic",
            "Encryptor Base Plate Schematic",
            "Udder Decoration Schematic",
            "Do Not Enter Sign Schematic",
            "Satellite Reflector Disc Schematic",
            "Toilet Paper Schematic",
            "Packing Sign Schematic",
            "Tower Pole Schematic",
            "Concrete Big Barrier Schematic",
            "Potted Vine Plant Schematic",
            "Scrap Barrier Schematic",
            "Warehouse Wall Light Schematic",
            "Shack Light Schematic",
            "Crane Hook Block Schematic",
            "Metal Storage Handle Schematic",
            "Water Tank Schematic",
            "Scaffolding Step Schematic",
            "Large Metal Storage Lamp Schematic",
            "Paint Bucket Schematic",
            "Crane Cable Roll Schematic",
            "Small Steel Bracket Schematic",
            "Staircase Wedge Schematic",
            "Main Humidifier Schematic",
            "Concrete Block Mould Schematic",
            "Potted Blooming Cactus Schematic",
            "Potted Blue Flower Schematic",
            "Small Tank Schematic",
            "Shelf Pillar Schematic",
            "Handle Schematic",
            "Generator E Schematic",
            "Fan Blade Schematic",
            "Generator Pipe Four Way Schematic",
            "Wires Concave Bend Schematic",
            "Banner Schematic",
            "Onion Box Schematic",
            "Industrial Beam End Schematic",
            "Metal Support Schematic",
            "Unfolded Onion Box Schematic",
            "Mug Schematic",
            "Metal Storage Beam Schematic",
            "Nut Schematic",
            "Screw Schematic",
            "Mannequin Boot Schematic",
            "Falling Objects Sign Schematic",
            "Shack Half Wall Schematic",
            "Mannequin Hand Schematic",
            "Wooden Crate Schematic",
            "Slippery Surface Sign Schematic",
            "Kitchen Counter Schematic",
            "Duct End Schematic",
            "License Plate Schematic",
            "Pipe Short Schematic",
            "Traffic Sign Schematic",
            "Staircase Landing Schematic",
            "Maintenance Ship Door Schematic",
            "Tower Pole Top Schematic",
            "Open Sign Schematic",
            "Paper Stack Schematic",
            "Duct Holder Schematic",
            "Toilet Schematic",
            "Pillow Schematic",
            "Potted Seed Plant Schematic",
            "Barrier Stand Schematic",
            "Broken Concrete Medium Schematic",
            "Broken Concrete Small Schematic",
            "Locker Schematic",
            "Plant Container Schematic",
            "Industrial Beam Long Schematic",
            "Shack Shade Sails Schematic",
            "Cubicle Wall Schematic",
            "Plunger Schematic",
            "Farmbot Target Schematic",
            "Refined Lemonium Schematic",
            "Potted Cactus Schematic",
            "Metallic Tube Straight Schematic",
            "Produce Billboard Schematic",
            "Refined Nimbolium Schematic",
            "Frame Beam End Schematic",
            "Metallic Tube Bend Schematic",
            "Crane Body Schematic",
            "Pack Instructions Sign Schematic",
            "Staircase Step Schematic",
            "Warehouse Ventilation Tee Schematic",
            "Frame Beam Long Schematic",
            "Industrial Beam Crossing Schematic",
            "Fridge Schematic",
            "Metallic Tube Schematic",
            "Medium Tank Schematic",
            "Construction Pallet Schematic",
            "Stacked Crates Schematic",
            "Women Sign Schematic",
            "Recycling Bin Schematic",
            "Generator D Schematic",
            "Potted Plant Schematic",
            "Work Light Schematic",
            "Stand Support Base Schematic",
            "Generator Pipe Holder Schematic",
            "Holder Support Bend Schematic",
            "Reflector Antenna Schematic",
            "Warehouse Ventilation Drum Schematic",
            "Antenna Schematic",
            "Cucumber Box Schematic",
            "Stand Support Long Schematic",
            "Support Pillar Schematic",
            "I-Beam End Schematic",
            "Wood Box Schematic",
            "Wires Convex Bend Schematic",
            "Duct Corner Schematic",
            "Carrot Box Schematic",
        ])
        schematicboxes.add_locations(schematicboxes_locations, ScrapMechanicLocation)






