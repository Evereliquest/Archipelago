from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import ScrapMechanicWorld

ITEM_NAME_TO_ID = {

    # Initial Schematics
    # Always create 9 below (or do it game side, idc)
    "Scrap Gas Engine Schematic": 101,
    "Scrap Driver's Seat Schematic": 102,
    "Scrap Seat Schematic": 103,
    "Scrap Wheel Schematic": 104,
    "Bearing Schematic": 105,
    "Connect Tool Schematic": 106,
    "Switch Schematic": 107,
    "Gasoline Schematic": 108,
    "Portable Craftbot Schematic": 109,

    # Key Items
    # Tools with options, Whistle always
    "Sledge Hammer Unlock": 121,
    "Lift Unlock": 122,
    "New Best Friend Whistle": 123,

    # Grow Labs
    # Always randomized if it's within the goal number
    "Grow Lab Key 1": 151,
    "Grow Lab Key 2": 152,
    "Grow Lab Key 3": 153,
    "Grow Lab Key 4": 154,
    "Grow Lab Key 5": 155,
    "Grow Lab Key 6": 156,
    "Grow Lab Key 7": 157,

    # Grow Lab Rewards
    # Always Randomize, Add location to what goal is
    "Large Chest Schematic": 181,  # First Grow Lab
    "Beehive Schematic": 182,  # Second Grow Lab
    "Freezer Schematic": 183,  # Third Grow Lab
    "Spud Shotgun Schematic": 184,  # Fourth Grow Lab
    "Thruster Schematic": 185,  # Fifth Grow Lab
    "XXL Chest Schematic": 186,  # Sixth Grow Lab
    "Fireworks Schematic": 187,  # Seventh Grow Lab

    # Extra Rewards for Grow Labs
    # Always Randomize, Add Locations for enough rewards to goal
    "Net Block Schematic": 211,  # First Reward
    "Punched Steel Block Schematic": 212,  # First Reward

    "Glass Tile Block Schematic": 213,  # Second Reward
    "Barrier Block Schematic": 214,  # Second Reward

    "Plastic Block Schematic": 215,  # Third Reward
    "Bubble Plastic Block Schematic": 216,  # Third Reward

    "Tile Block Schematic": 217,  # Fourth Reward
    "Brick Block Schematic": 218,  # Fourth Reward
    "Restroom Block Schematic": 219,  # Fourth Reward

    "Concrete Slab Block Schematic": 220,  # Fifth Reward
    "Striped Net Block Schematic": 221,  # Fifth Reward
    "Square Mesh Block Schematic": 222,  # Fifth Reward

    "Diamond Plate Block Schematic": 223,  # Sixth Reward
    "Extruded Metal Block Schematic": 224,  # Sixth Reward
    "Aluminum Block Schematic": 225,  # Sixth Reward

    "Cracked Concrete Block Schematic": 226,  # Seventh Reward
    "Worn Metal Block Schematic": 227,  # Seventh Reward
    "Rusted Metal Block Schematic": 228,  # Seventh Reward
    "Plaster Block Schematic": 229,  # Seventh Reward
    "Painted Wall Block Schematic": 230,  # Seventh Reward
    "Insulation Block Schematic": 231,  # Seventh Reward

    # Bots
    # With option
    "Craftbot Unlock": 261,
    "Refinebot Unlock": 262,
    "Cookbot Unlock": 263,
    "Dressbot Unlock": 264,
    "Resource Collector Unlock": 265,

    "Crushbot Unlock": 266,
    "Prospectorbot Unlock": 267,
    "Sawbot Unlock": 268,

    "Schematic Bot Unlock": 269,

    # Plants
    # With option, otherwise vanilla (growlabs)
    "Cotton Seed Unlock": 291,
    "Pigment Flower Seed Unlock": 292,
    "Potato Seed Unlock": 293,
    "Tomato Seed Unlock": 294,
    "Carrot Seed Unlock": 295,
    "Redbeet Seed Unlock": 296,
    "Banana Seed Unlock": 297,
    "Chili Seed Unlock": 298,  # What does unlock mean for this? Probably allow buying in either trader
    "Blueberry Seed Unlock": 299,
    "Orange Seed Unlock": 300,
    "Broccoli Seed Unlock": 301,
    "Pineapple Seed Unlock": 302,

    # Main Quests
    # Different for each, log book probably with option? (maybe condense it with hammer and lift into one?
    # Spud gun if sanity yes(so either main or spud sanity = yes)
    # All Else are 0= Fully vanilla, 1= randomized with no location replacement, 2= location replacement

    "Log Book Unlock": 331,  # Getting Started Check if theres actually a flag for this
    "Respawn Bed Schematic": 332,  # From A Strander In Need aka clear ruin
    "Saw Blade Schematic": 333,  # From A Strander In Need aka clear ruin
    "Gas Container Schematic": 334,  # From Home is where your couch is aka Build Watchtower
    "Spud Gun Schematic": 335,  # From Home is where your couch is aka Build Watchtower
    "Fire Extinguisher Schematic": 336,# From Built To Last aka Rebuild Watchtower
    # Randomized the 4 access cards if enabled


    # Supply Quests
    # Scrap gun if either spud of supply sanity enabled
    # All Else are 0= Fully vanilla, 1= randomized with no location replacement, 2= location replacement

    "Scrap Spud Gun Schematic": 361,
    "Piston Schematic": 362,
    "Drill Schematic": 363,
    "Fertilizer Schematic": 364,
    "Water Container Schematic": 365,
    "Water Cannon Schematic": 366,
    "Potato Ammo Container Schematic": 367,
    "Mountable Spud Gun Schematic": 368,
    "Cornade Schematic": 369,
    "Battery Schematic": 370,
    "Battery Container Schematic": 371,
    "Electric Engine Schematic": 372,
    "Alarm Clock Schematic": 373,
    "Hot Potato Schematic": 374,
    "Fire Launcher Schematic": 375,
    "Spaceship Floor Block Schematic": 376,
    "Spaceship Block Schematic": 377,
    "Growbed Schematic": 378,

    # Side Quests
    # On or Off
    "Bonsai Tree Schematic": 401,
    "Flytrap Plant Schematic": 402,
    "Green Totebot Statue Schematic": 403,
    "Blue Totebot Statue Schematic": 404,
    "Yellow Totebot Statue Schematic": 405,
    "Red Totebot Statue Schematic": 406,

    # Farmer Quests
    # On or Off
    "Table Lamp Schematic": 431,
    "Bowl Schematic": 432,
    "Coffee Pot Schematic": 433,
    "Male Mechanic Statue Schematic": 434,
    "Female Mechanic Statue Schematic": 435,
    "Maintenance Ship Statue Schematic": 436,
    "Safe Schematic": 437,
    "Bowling Ball Schematic": 438,
    "Ivy Pipe Straight Schematic": 439,
    "Ivy Pipe Bend Schematic": 440,
    "Ivy Pipe T Schematic": 441,
    "Lattice Panel Schematic": 442,
    "Door Handle Schematic": 443,
    "Modular Sofa Schematic": 444,
    "Modular Sofa Armrest Schematic": 445,
    "Lowrider Plaque Schematic": 446,
    "Wire Wheel Schematic": 447,
    "Wind Shield Schematic": 448,
    "Car Front Panel Schematic": 449,
    "Car Back Panel Schematic": 450,
    "Car Bumper Schematic": 451,
    "Back Mirror Schematic": 452,
    "Side Mirror Schematic": 453,
    "Synth Schematic": 454,
    "Computer Schematic": 455,
    "Fountain Schematic": 456,
    "Gas Stove Schematic": 457,
    "Kitchen Pot Schematic": 458,
    "Woc Picture Schematic": 459,

    # Scrapper Quests
    # On or Off
    "Farmbot Statue Schematic": 481,
    "Gold Platinum Bearing Schematic": 482,
    "Lava Lamp Schematic": 483,
    "Anvil Schematic": 484,
    "Beach Ball Schematic": 485,
    "Bottle Garden Schematic": 486,

    # Trader
    # Probably leave outfits alone, as well as "bundles" like sunshake and soil bag
    # Schematics can be randomized with 0 1 and 2, to either be vanilla, random, or random with locations
    "Timer Schematic": 511,
    "Sensor Schematic": 512,
    "Logic Gate Schematic": 513,
    "Ladder Schematic": 514,
    "Driver's Saddle Seat Schematic": 515,
    "Saddle Seat Schematic": 516,
    "Sport Suspension With Bearing Schematic": 517,
    "Off-Road Suspension With Bearing Schematic": 518,
    "Carpet Block Schematic": 519,
    "Path Light Block Schematic": 520,
    "Armored Glass Block Schematic": 521,
    "Concrete Big Foundation Schematic": 522,
    "Concrete Small Foundation Schematic": 523,
    "Concrete Pillar Schematic": 524,
    "Concrete Big Barrier Schematic": 525,
    "Concrete Small Barrier Schematic": 526,

    # Mining Hub Trading
    # Depends on option like other choice ones
    # If Enabled, randomize seed unlock, turret, wheel, other schematics,
    # leave outfit and other parts so not locations, create them if you wish
    "Plasma Drill Schematic": 551,  # From Trashbot Defeat
    "Progressive Access Card": 552,

    "Turret Seat Schematic": 553,
    "Sticky Wheel Schematic": 554,
    "Chemical Container Schematic": 555,
    "Clay Schematic": 556,
    "Glowstick Schematic": 557,
    "Circuit Board Schematic": 558,
    "Small Explosive Canister Schematic": 559,
    "Large Explosive Canister Schematic": 560,
    "Spudling Gun Schematic": 561,
    "Clay Gun Schematic": 562,
    "Mountable Glow Gun Schematic": 563,
    "Sunshake Schematic": 564,
    "Range Light Schematic": 565,
    "Range Light Large Schematic": 566,
    "Fancy Bed Schematic": 567,
    "Tier 3 Wood Block Schematic": 568,
    "Tier 3 Concrete Block Schematic": 569,
    "Tier 3 Metal Block Schematic": 570,
    "Fancy Carpet Block Schematic": 571,
    "Scrap Canister Frame Schematic": 572,
    "Scrap Barrier Schematic": 573,
    "Scrap Beam Schematic": 574,
    "Scrap Stair Schematic": 575,
    "Scrap Cube Schematic": 576,
    "Monster Wheel Schematic": 577,
    "Monster Wheel Big Schematic": 578,

    # These get created with Initial Schematics enabled
    "Paint Tool Schematic": 641,
    "Weld Tool Schematic": 642,
    "Cardboard Block Schematic": 643,
    "Wood Block Level 1 Schematic": 644,
    "Wood Block Level 2 Schematic": 645,
    "Metal Block Level 1 Schematic": 646,
    "Metal Block Level 2 Schematic": 647,
    "Sand Block Schematic": 648,
    "Concrete Block Level 1 Schematic": 649,
    "Concrete Block Level 2 Schematic": 650,
    "Glass Block Schematic": 651,
    "Button Schematic": 652,
    "Sport Suspension Schematic": 653,
    "Off-Road Suspension Schematic": 654,
    "Gas Engine Schematic": 655,
    "Driver's Seat Schematic": 656,
    "Seat Schematic": 657,
    "Controller Schematic": 658,
    "Small Digital Sign Schematic": 659,
    "Medium Digital Sign Schematic": 660,
    "Large Digital Sign Schematic": 661,
    "Radio Schematic": 662,
    "Horn Schematic": 663,
    "Scrap Chest Schematic": 664,
    "Small Chest Schematic": 665,
    "Vacuum Pump Schematic": 666,
    "Vacuum Pipe Schematic": 667,
    "Vacuum Pipe Corner Schematic": 668,
    "Vacuum Pipe T Schematic": 669,
    "Water Bucket Schematic": 670,
    "Soil Bag Schematic": 671,
    "Water Schematic": 672,
    "Chemical Schematic": 673,
    "Crude Oil Schematic": 674,
    "Glue Schematic": 675,
    "Paint Ammo Schematic": 676,
    "Ember Schematic": 677,
    "Wheel Schematic": 678,
    "Big Wheel Schematic": 679,
    "Beacon Schematic": 680,
    "Headlight Schematic": 681,
    "Solid Net Block Schematic": 682,
    "Small Pipe Short Schematic": 683,
    "Small Pipe Long Schematic": 684,
    "Small Pipe Bend Schematic": 685,
    "Small Pipe Tee Schematic": 686,
    "Small Pipe Corner Schematic": 687,
    "Small Pipe Four Way Schematic": 688,
    "Small Pipe Four Way Tee Schematic": 689,
    "Small Pipe Five Way Schematic": 690,
    "Small Pipe Six Way Schematic": 691,
    "Large Windshield Schematic": 692,
    "Small Windshield Schematic": 693,

    # Schematic Boxes
    # Seperate this into a range of settings, os they can choose intensity
    # All are currently created with the setting
    "Steel Pallet Schematic": 801,
    "Duct Long Schematic": 802,
    "Industrial Beam Four Way Schematic": 803,
    "Small Narrow Warehouse Ramp Schematic": 804,
    "Valve Schematic": 805,
    "Wires Long Schematic": 806,
    "Stop Sign Schematic": 807,
    "Giant Pipe Glass Long Schematic": 808,
    "Pipe Long Schematic": 809,
    "Berry BillBoard Schematic": 810,
    "Large Pipe Join Schematic": 811,
    "Scaffold Frame Schematic": 812,
    "Ventilation Grid Schematic": 813,
    "Water Dispenser Schematic": 814,
    "Shack Roof Schematic": 815,
    "Mop Set Schematic": 816,
    "Carpet Roll Schematic": 817,
    "Window Schematic": 818,
    "Warehouse Sink Schematic": 819,
    "Encryptor Holder Schematic": 820,
    "Broken Concrete Large Schematic": 821,
    "Open Plant Container Schematic": 822,
    "Warehouse Crate Schematic": 823,
    "Stand Support Center Schematic": 824,
    "Window With Curtains Schematic": 825,
    "Air Conditioner Schematic": 826,
    "Grass Container Schematic": 827,
    "Beware Farmbots Sign Schematic": 828,
    "Large Support Structure Schematic": 829,
    "Totebot Head: Bass, Schematic": 830,
    "Warehouse Wide Spotlight Schematic": 831,
    "Giant Pipe Glass Corner Schematic": 832,
    "Large Pipe Corner Schematic": 833,
    "Frame Beam Corner Schematic": 834,
    "Banana Box Schematic": 835,
    "Ship Blinds Schematic": 836,
    "Office Table A Schematic": 837,
    "Exit Sign Schematic": 838,
    "Generator Pipe Tee Schematic": 839,
    "Hollow Concrete Schematic": 840,
    "Totebot Head: Blip, Schematic": 841,
    "Satellite Dish Schematic": 842,
    "Stand Support Schematic": 843,
    "Packing Lamp Schematic": 844,
    "I-Beam Holder Schematic": 845,
    "Staircase Baluster Schematic": 846,
    "Traffic Cone Schematic": 847,
    "Office Chair Base Schematic": 848,
    "Warehouse Ventilation Mount": 849,
    "Large Taperoll Schematic": 850,
    "Hard Work Sign Schematic": 851,
    "Man Sign Schematic": 852,
    "Net Fence Schematic": 853,
    "Sale Sign Schematic": 854,
    "Herbs Pot Schematic": 855,
    "Generator Coil Corner Schematic": 856,
    "Cup Holder Schematic": 857,
    "Haystack Schematic": 858,
    "Scaffold Pallet Ramp Schematic": 859,
    "Fresh Neon Sign Schematic": 860,
    "Crane Loading Floor Schematic": 861,
    "Staircase Railing Join Schematic": 862,
    "Small Support Structure Schematic": 863,
    "Shack Wall Schematic": 864,
    "Tubes Long Schematic": 865,
    "Elevator Sign Schematic": 866,
    "Metal Storage Corner C Schematic": 867,
    "Warehouse Brick Lamp Schematic": 868,
    "Skull Sign Schematic": 869,
    "I-Beam Corner Schematic": 870,
    "Cash Register Schematic": 871,
    "Net Frame Schematic": 872,
    "Large Pipe Extension Schematic": 873,
    "Wires Bend Schematic": 874,
    "Executive Office Chair Foot Schematic": 875,
    "Support Structure Schematic": 876,
    "Trigger Frame Schematic": 877,
    "Corner Brace Schematic": 878,
    "Arrow Sign Schematic": 879,
    "Power Generator Side Schematic": 880,
    "Industrial Beam Corner Schematic": 881,
    "Encryptor Frame Beam Schematic": 882,
    "Small Warehouse Ramp Schematic": 883,
    "Encryptor Frame Top Schematic": 884,
    "Office Table Leg Schematic": 885,
    "Bathtub Schematic": 886,
    "Sink Schematic": 887,
    "Power Station Schematic": 888,
    "Large Pipe Compressor Schematic": 889,
    "Fan Blade Cap Schematic": 890,
    "Giant Pipe Corner Schematic": 891,
    "Industrial Beam Corner Bend Schematic": 892,
    "Sound Isolation Large Schematic": 893,
    "Metal Storage Support Schematic": 894,
    "Wood Freight Crate Schematic": 895,
    "Crane Leg Schematic": 896,
    "Support Pillar Stand Schematic": 897,
    "Warehouse Ventilation Long Schematic": 898,
    "Ship Light Schematic": 899,
    "Warehouse Sign Schematic": 900,
    "Office Table B Schematic": 901,
    "Large Pipe Cap Schematic": 902,
    "Bathroom Stall Door Schematic": 903,
    "Totebot Head: Percussion, Schematic": 904,
    "Long I-Beam Schematic": 905,
    "Office Chair Schematic": 906,
    "Sickle Down Billboard Schematic": 907,
    "Packing Table Schematic": 908,
    "Pipe Corner Schematic": 909,
    "Net Frame Hatch Schematic": 910,
    "Metal Storage Floor Schematic": 911,
    "Square Window Schematic": 912,
    "Large Pipe Long Schematic": 913,
    "Crane Top Schematic": 914,
    "U-Beam Schematic": 915,
    "Small Rectangular Window Schematic": 916,
    "Holder Support Leg Base Schematic": 917,
    "Sunshake Vending Machine Schematic": 918,
    "Calendar Schematic": 919,
    "Generator A Schematic": 920,
    "Warehouse Square Light Schematic": 921,
    "Window With Blinds Schematic": 922,
    "Ship Shelf Schematic": 923,
    "Large Narrow Warehouser Ramp Schematic": 924,
    "Industrial Beam Short Schematic": 925,
    "Cement Mix Schematic": 926,
    "Staircase Ramp Schematic": 927,
    "Giant Pipe Schematic": 928,
    "Tubes Short Schematic": 929,
    "Rounded Frame Corner Schematic": 930,
    "Old Restroom Mirror Schematic": 931,
    "Large Pipe Mount Schematic": 932,
    "Metal Storage Ramp Schematic": 933,
    "Ship Ceiling Ventilation Schematic": 934,
    "Giant Pipe Holder Schematic": 935,
    "Generator Tank Schematic": 936,
    "Large Tank Schematic": 937,
    "Sound Isolation Small Schematic": 938,
    "Warehouse Spotlight Schematic": 939,
    "Fuse Box Schematic": 940,
    "Table Support Schematic": 941,
    "Fan Base Schematic": 942,
    "Metal Column Schematic": 943,
    "Wood Stairs Schematic": 944,
    "Wires Short Schematic": 945,
    "Banner Holder Schematic": 946,
    "Duct Join Schematic": 947,
    "Concave Wedge Schematic": 948,
    "Steel Support Bracket Schematic": 949,
    "Holder Support Leg Schematic": 950,
    "Construction Zone Sign Schematic": 951,
    "Unfolded Grow Box Schematic": 952,
    "Wrapping Roll Schematic": 953,
    "Ventilation Frame Schematic": 954,
    "Hay Bale Schematic": 955,
    "Old Fruit Stand Schematic": 956,
    "Large Rectangular Window Schematic": 957,
    "Warehouse Ventilation Short Schematic": 958,
    "Office Sign Schematic": 959,
    "Big Pot Schematic": 960,
    "Generator C Schematic": 961,
    "Wood Cable Spool Schematic": 962,
    "Warehouse Fluorescent Light Schematic": 963,
    "Road Sign Base Schematic": 964,
    "Broken Clock Schematic": 965,
    "Blueberry Juice Cylinder Schematic": 966,
    "Beetroot Box Schematic": 967,
    "Large Warehouse Ramp Schematic": 968,
    "Generator Coil Segment Schematic": 969,
    "Vegetable Box Schematic": 970,
    "Baby Duck Statuette Schematic": 971,
    "Scaffold Plastic Wall Schematic": 972,
    "Frame Beam Short Schematic": 973,
    "Giant Pipe Tee Schematic": 974,
    "Staircase Short Railing Schematic": 975,
    "Small Taperolls Schematic": 976,
    "Generator Pipe Long Schematic": 977,
    "Warehouse Spot Small Schematic": 978,
    "Staircase Long Railing Schematic": 979,
    "Generator Pipe Corner Schematic": 980,
    "Large Pipe Short Schematic": 981,
    "Oily Toilet Seat Schematic": 982,
    "Generator Pipe Short Schematic": 983,
    "Short I-Beam Schematic": 984,
    "Scaffold Plank Schematic": 985,
    "Utility Sign Schematic": 986,
    "Tubes Join Schematic": 987,
    "Small Potted Plant Schematic": 988,
    "Unfolded Banana Box Schematic": 989,
    "Farmer Target Schematic": 990,
    "Fruit Box Schematic": 991,
    "Orange Box Schematic": 992,
    "Metal Window Schematic": 993,
    "Generator B Schematic": 994,
    "Wood Freight Shell Schematic": 995,
    "Shelf Support Schematic": 996,
    "Crane Panel Schematic": 997,
    "Tubes Corner Schematic": 998,
    "File Cabinet Schematic": 999,
    "Encryptor Base Schematic": 1000,
    "Scaffold Ledger Schematic": 1001,
    "Metal Storage Corner A Schematic": 1002,
    "Crane Hook Schematic": 1003,
    "Giant Pipe Bracer Schematic": 1004,
    "Executive Office Chair Schematic": 1005,
    "Caution Sign Schematic": 1006,
    "Stand Support A Schematic": 1007,
    "Duct Short Schematic": 1008,
    "Warehouse Ventilation Corner Schematic": 1009,
    "Mattress Schematic": 1010,
    "Pipe Join Schematic": 1011,
    "Carpet Spool Holder Schematic": 1012,
    "Totebot Head: Synth, Schematic": 1013,
    "Tomato Juice Cylinder Schematic": 1014,
    "Packing Table Holder Schematic": 1015,
    "Storage Sign Schematic": 1016,
    "Staircase Banister Schematic": 1017,
    "Broken Microwave Schematic": 1018,
    "Welcome Sign Schematic": 1019,
    "Shack Awning Schematic": 1020,
    "Danger Sign Schematic": 1021,
    "Standard Box Schematic": 1022,
    "Crane Wheel Schematic": 1023,
    "Metal Storage Corner B Schematic": 1024,
    "Base Extension Schematic": 1025,
    "Tall Shelf Support Schematic": 1026,
    "Shelf Schematic": 1027,
    "Frame Beam Light Schematic": 1028,
    "Encryptor Base Plate Schematic": 1029,
    "Udder Decoration Schematic": 1030,
    "Do Not Enter Sign Schematic": 1031,
    "Satellite Reflector Disc Schematic": 1032,
    "Toilet Paper Schematic": 1033,
    "Packing Sign Schematic": 1034,
    "Tower Pole Schematic": 1035,
    "Potted Vine Plant Schematic": 1036,
    "Warehouse Wall Light Schematic": 1037,
    "Shack Light Schematic": 1038,
    "Crane Hook Block Schematic": 1039,
    "Metal Storage Handle Schematic": 1040,
    "Water Tank Schematic": 1041,
    "Scaffolding Step Schematic": 1042,
    "Large Metal Storage Lamp Schematic": 1043,
    "Paint Bucket Schematic": 1044,
    "Crane Cable Roll Schematic": 1045,
    "Small Steel Bracket Schematic": 1046,
    "Staircase Wedge Schematic": 1047,
    "Main Humidifier Schematic": 1048,
    "Concrete Block Mould Schematic": 1049,
    "Potted Blooming Cactus Schematic": 1050,
    "Potted Blue Flower Schematic": 1051,
    "Small Tank Schematic": 1052,
    "Shelf Pillar Schematic": 1053,
    "Handle Schematic": 1054,
    "Generator E Schematic": 1055,
    "Fan Blade Schematic": 1056,
    "Generator Pipe Four Way Schematic": 1057,
    "Wires Concave Bend Schematic": 1058,
    "Banner Schematic": 1059,
    "Onion Box Schematic": 1060,
    "Industrial Beam End Schematic": 1061,
    "Metal Support Schematic": 1062,
    "Unfolded Onion Box Schematic": 1063,
    "Mug Schematic": 1064,
    "Metal Storage Beam Schematic": 1065,
    "Nut Schematic": 1066,
    "Screw Schematic": 1067,
    "Mannequin Boot Schematic": 1068,
    "Falling Objects Sign Schematic": 1069,
    "Shack Half Wall Schematic": 1070,
    "Mannequin Hand Schematic": 1071,
    "Wooden Crate Schematic": 1072,
    "Slippery Surface Sign Schematic": 1073,
    "Kitchen Counter Schematic": 1074,
    "Duct End Schematic": 1075,
    "License Plate Schematic": 1076,
    "Pipe Short Schematic": 1077,
    "Traffic Sign Schematic": 1078,
    "Staircase Landing Schematic": 1079,
    "Maintenance Ship Door Schematic": 1080,
    "Tower Pole Top Schematic": 1081,
    "Open Sign Schematic": 1082,
    "Paper Stack Schematic": 1083,
    "Duct Holder Schematic": 1084,
    "Toilet Schematic": 1085,
    "Pillow Schematic": 1086,
    "Potted Seed Plant Schematic": 1087,
    "Barrier Stand Schematic": 1088,
    "Broken Concrete Medium Schematic": 1089,
    "Broken Concrete Small Schematic": 1090,
    "Locker Schematic": 1091,
    "Plant Container Schematic": 1092,
    "Industrial Beam Long Schematic": 1093,
    "Shack Shade Sails Schematic": 1094,
    "Cubicle Wall Schematic": 1095,
    "Plunger Schematic": 1096,
    "Farmbot Target Schematic": 1097,
    "Potted Cactus Schematic": 1098,
    "Metallic Tube Straight Schematic": 1099,
    "Produce Billboard Schematic": 1100,
    "Frame Beam End Schematic": 1101,
    "Metallic Tube Bend Schematic": 1102,
    "Crane Body Schematic": 1103,
    "Pack Instructions Sign Schematic": 1104,
    "Staircase Step Schematic": 1105,
    "Warehouse Ventilation Tee Schematic": 1106,
    "Frame Beam Long Schematic": 1107,
    "Industrial Beam Crossing Schematic": 1108,
    "Fridge Schematic": 1109,
    "Metallic Tube Schematic": 1110,
    "Medium Tank Schematic": 1111,
    "Construction Pallet Schematic": 1112,
    "Stacked Crates Schematic": 1113,
    "Women Sign Schematic": 1114,
    "Recycling Bin Schematic": 1115,
    "Generator D Schematic": 1116,
    "Potted Plant Schematic": 1117,
    "Work Light Schematic": 1118,
    "Stand Support Base Schematic": 1119,
    "Generator Pipe Holder Schematic": 1120,
    "Holder Support Bend Schematic": 1121,
    "Reflector Antenna Schematic": 1122,
    "Warehouse Ventilation Drum Schematic": 1123,
    "Antenna Schematic": 1124,
    "Cucumber Box Schematic": 1125,
    "Stand Support Long Schematic": 1126,
    "Support Pillar Schematic": 1127,
    "I-Beam End Schematic": 1128,
    "Wood Box Schematic": 1129,
    "Wires Convex Bend Schematic": 1130,
    "Duct Corner Schematic": 1131,
    "Carrot Box Schematic": 1132,


    "Extra Nothing": 1200,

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
    "New Best Friend Whistle": ItemClassification.useful,

    # Bots
    "Craftbot Unlock": ItemClassification.progression | ItemClassification.useful,
    "Refinebot Unlock": ItemClassification.progression | ItemClassification.useful,
    "Cookbot Unlock": ItemClassification.progression | ItemClassification.useful,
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
    "Chili Seed Unlock": ItemClassification.progression | ItemClassification.useful,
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
    "Fire Extinguisher Schematic": ItemClassification.useful,

    # Supply Quests
    "Scrap Spud Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Piston Schematic": ItemClassification.progression | ItemClassification.useful,
    "Drill Schematic": ItemClassification.progression | ItemClassification.useful,
    "Fertilizer Schematic": ItemClassification.useful,
    "Water Container Schematic": ItemClassification.progression | ItemClassification.useful,
    "Water Cannon Schematic": ItemClassification.progression | ItemClassification.useful,
    "Potato Ammo Container Schematic": ItemClassification.progression | ItemClassification.useful,
    "Mountable Spud Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Cornade Schematic": ItemClassification.useful,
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
    "Wire Wheel Schematic": ItemClassification.progression,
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
    "Punched Steel Block Schematic": ItemClassification.useful,
    "Glass Tile Block Schematic": ItemClassification.useful,
    "Barrier Block Schematic": ItemClassification.useful,
    "Plastic Block Schematic": ItemClassification.progression,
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
    "Progressive Access Card": ItemClassification.progression,

    "Turret Seat Schematic": ItemClassification.progression | ItemClassification.useful,
    "Sticky Wheel Schematic": ItemClassification.progression | ItemClassification.useful,
    "Chemical Container Schematic": ItemClassification.progression | ItemClassification.useful,
    "Clay Schematic": ItemClassification.useful,
    "Glowstick Schematic": ItemClassification.useful,
    "Circuit Board Schematic": ItemClassification.useful,
    "Small Explosive Canister Schematic": ItemClassification.useful,
    "Large Explosive Canister Schematic": ItemClassification.useful,
    "Spudling Gun Schematic": ItemClassification.progression | ItemClassification.useful,
    "Clay Gun Schematic": ItemClassification.useful,
    "Mountable Glow Gun Schematic": ItemClassification.useful,
    "Sunshake Schematic": ItemClassification.useful,
    "Range Light Schematic": ItemClassification.useful,
    "Range Light Large Schematic": ItemClassification.useful,
    "Fancy Bed Schematic": ItemClassification.useful,
    "Tier 3 Wood Block Schematic": ItemClassification.useful,
    "Tier 3 Concrete Block Schematic": ItemClassification.useful,
    "Tier 3 Metal Block Schematic":  ItemClassification.useful,
    "Fancy Carpet Block Schematic": ItemClassification.filler,
    "Scrap Canister Frame Schematic": ItemClassification.filler,
    "Scrap Barrier Schematic": ItemClassification.filler,
    "Scrap Beam Schematic": ItemClassification.filler,
    "Scrap Stair Schematic": ItemClassification.filler,
    "Scrap Cube Schematic": ItemClassification.filler,
    "Monster Wheel Schematic": ItemClassification.progression | ItemClassification.useful,
    "Monster Wheel Big Schematic": ItemClassification.progression | ItemClassification.useful,

    # Initial Schematics
    "Scrap Gas Engine Schematic": ItemClassification.progression| ItemClassification.useful,
    "Scrap Driver's Seat Schematic": ItemClassification.progression| ItemClassification.useful,
    "Scrap Seat Schematic": ItemClassification.progression,
    "Scrap Wheel Schematic": ItemClassification.progression| ItemClassification.useful,
    "Bearing Schematic": ItemClassification.progression| ItemClassification.useful,
    "Connect Tool Schematic": ItemClassification.progression| ItemClassification.useful,
    "Switch Schematic": ItemClassification.progression| ItemClassification.useful,
    "Gasoline Schematic": ItemClassification.progression| ItemClassification.useful,
    "Portable Craftbot Schematic": ItemClassification.progression,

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
    "Potted Cactus Schematic": ItemClassification.filler,
    "Metallic Tube Straight Schematic": ItemClassification.filler,
    "Produce Billboard Schematic": ItemClassification.filler,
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

    "Chests With Ports": [
        "Small Chest Schematic",
        "Large Chest Schematic",
        "XXL Chest Schematic",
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

    "Farmer Prog Items": [
        "Net Block Schematic",
        "Barrier Block Schematic",
        "Plastic Block Schematic",
        "Bubble Plastic Block Schematic",
        "Net Block Schematic",

        "Shack Roof Schematic",
        "Grass Container Schematic",
        "Herbs Pot Schematic",
        "Corner Brace Schematic",
        "Generator Pipe Short Schematic",
        "Maintenance Ship Door Schematic",
        "Potted Plant Schematic",
        "Small Pipe Tee Schematic",
        "Shack Light Schematic",
        "Arrow Sign Schematic",
        "Metal Column Schematic",
        "Stand Support A Schematic",
        "Small Rectangular Window Schematic",
        "Concave Wedge Schematic",
        "Wooden Crate Schematic",
        "Shack Half Wall Schematic",
        "Mug Schematic",
        "Screw Schematic",
        "Small Potted Plant Schematic",
        "Potted Blue Flower Schematic",
        "Potted Cactus Schematic",
        "Potted Vine Plant Schematic",
        "Potted Blooming Cactus Schematic",
        "Small Pipe Short Schematic",
        "Satellite Dish Schematic",
        "Staircase Long Railing Schematic",
        "Handle Schematic",
        "Staircase Wedge Schematic",

        "Road Sign Base Schematic",
        "Staircase Short Railing Schematic",
        "Staircase Banister Schematic",
        "Tower Pole Schematic",
        "Tower Pole Top Schematic",
        "Pipe Long Schematic",
        "Large Pipe Join Schematic",
        "Pipe Join Schematic",
        "Shack Awning Schematic",
        "Totebot Head: Blip, Schematic",
        "Sensor Schematic",
        "Pipe Corner Schematic",
        "Pipe Short Schematic",
        "Metallic Tube Bend Schematic",
        "Bathtub Schematic",
        "Table Support Schematic",
        "Stand Support Base Schematic",
        "Toilet Schematic",
        "Stand Support Long Schematic",
        "U-Beam Schematic",
    ],

    "Initial Schematics": [
        "Paint Tool Schematic",
        "Weld Tool Schematic",
        "Cardboard Block Schematic",
        "Wood Block Level 1 Schematic",
        "Wood Block Level 2 Schematic",
        "Metal Block Level 1 Schematic",
        "Metal Block Level 2 Schematic",
        "Sand Block Schematic",
        "Concrete Block Level 1 Schematic",
        "Concrete Block Level 2 Schematic",
        "Glass Block Schematic",
        "Button Schematic",
        "Sport Suspension Schematic",
        "Off-Road Suspension Schematic",
        "Gas Engine Schematic",
        "Driver's Seat Schematic",
        "Seat Schematic",
        "Controller Schematic",
        "Small Digital Sign Schematic",
        "Medium Digital Sign Schematic",
        "Large Digital Sign Schematic",
        "Radio Schematic",
        "Horn Schematic",
        "Scrap Chest Schematic",
        "Small Chest Schematic",
        "Vacuum Pump Schematic",
        "Vacuum Pipe Schematic",
        "Vacuum Pipe Corner Schematic",
        "Vacuum Pipe T Schematic",
        "Water Bucket Schematic",
        "Soil Bag Schematic",
        "Water Schematic",
        "Chemical Schematic",
        "Crude Oil Schematic",
        "Glue Schematic",
        "Paint Ammo Schematic",
        "Ember Schematic",
        "Wheel Schematic",
        "Big Wheel Schematic",
        "Beacon Schematic",
        "Headlight Schematic",
        "Solid Net Block Schematic",
        "Small Pipe Short Schematic",
        "Small Pipe Long Schematic",
        "Small Pipe Bend Schematic",
        "Small Pipe Tee Schematic",
        "Small Pipe Corner Schematic",
        "Small Pipe Four Way Schematic",
        "Small Pipe Four Way Tee Schematic",
        "Small Pipe Five Way Schematic",
        "Small Pipe Six Way Schematic",
        "Large Windshield Schematic",
        "Small Windshield Schematic",
    ],

    "Schematic Boxes": [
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
        "Generator A Schematic",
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
        "Potted Vine Plant Schematic",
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
        "Potted Cactus Schematic",
        "Metallic Tube Straight Schematic",
        "Produce Billboard Schematic",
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
    ],

}


class ScrapMechanicItem(Item):
    game = "Scrap Mechanic"


def get_random_filler_item_name(world: ScrapMechanicWorld) -> str:
    return "Extra Nothing"

def create_item_with_correct_classification(world: ScrapMechanicWorld, name: str) -> ScrapMechanicItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]


    if world.options.MainQuestSanity == 2:
        if name == "Punched Steel Block Schematic":
            classification = ItemClassification.progression


    if world.options.FarmerQuestSanity:
        if name in item_name_groups["Farmer Prog Items"]:
            classification = ItemClassification.progression


    if world.options.TraderSanity == 1 or world.options.TraderSanity == 2:
        if name == "Off-Road Suspension With Bearing Schematic":
            classification = ItemClassification.progression


    if name in item_name_groups["Initial Schematics"] and world.options.InitialSchematics:
        classification = ItemClassification.progression


    if world.options.SchematicBoxes:
        if name == "Plastic Block Schematic":
            classification = ItemClassification.progression

        if name == "Bubble Plastic Block Schematic":
            classification = ItemClassification.progression

        if name in item_name_groups["Schematic Boxes"]:
            classification = ItemClassification.progression


    return ScrapMechanicItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: ScrapMechanicWorld) -> None:
    itempool: list[Item] = [

        world.create_item("New Best Friend Whistle"),

        world.create_item("Grow Lab Key 1"),
        world.create_item("Net Block Schematic"),
        world.create_item("Punched Steel Block Schematic"),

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
            itempool.append(world.create_item("Progressive Access Card"))
            itempool.append(world.create_item("Progressive Access Card"))
            itempool.append(world.create_item("Progressive Access Card"))
            itempool.append(world.create_item("Progressive Access Card"))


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

        itempool.append(world.create_item("Progressive Access Card"))
        itempool.append(world.create_item("Progressive Access Card"))
        itempool.append(world.create_item("Progressive Access Card"))
        itempool.append(world.create_item("Progressive Access Card"))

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
        itempool.append(world.create_item("Potted Cactus Schematic"))
        itempool.append(world.create_item("Metallic Tube Straight Schematic"))
        itempool.append(world.create_item("Produce Billboard Schematic"))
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