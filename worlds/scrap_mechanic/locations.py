from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

if TYPE_CHECKING:
    from .world import ScrapMechanicWorld


LOCATION_NAME_TO_ID = {

    # Initial Locations
    "Build: Scrap Gas Engine": 101,
    "Build: Scrap Driver's Seat": 102,
    "Build: Scrap Seat": 103,
    "Build: Scrap Wheel": 104,
    "Build: Bearing": 105,
    "Build: Connect Tool": 106,
    "Build: Switch": 107,
    "Build: Gasoline": 108,
    "Build: Portable Craftbot": 109,

    # Grow Lab Locations
    "Grow Lab Completion 1": 131,
    "Grow Lab Completion 2": 132,
    "Grow Lab Completion 3": 133,
    "Grow Lab Completion 4": 134,
    "Grow Lab Completion 5": 135,
    "Grow Lab Completion 6": 136,
    "Grow Lab Completion 7": 137,

    "Grow Lab Optional Chest 1": 138,
    "Grow Lab Optional Chest 2": 139,
    "Grow Lab Optional Chest 3": 140,
    "Grow Lab Optional Chest 4": 141,
    "Grow Lab Optional Chest 5": 142,
    "Grow Lab Optional Chest 6": 143,
    "Grow Lab Optional Chest 7": 144,

    # Plant Locations
    "Cotton Harvest": 171,
    "Pigment Flower Harvest": 172,
    "Potato Harvest": 173,
    "Tomato Harvest": 174,
    "Carrot Harvest": 175,
    "Redbeet Harvest": 176,
    "Banana Harvest": 177,
    "Chili Harvest": 178,
    "Blueberry Harvest": 179,
    "Orange Harvest": 180,
    "Broccoli Harvest": 181,
    "Pineapple Harvest": 182,

    # Quest Locations
    "Quest: Getting Started": 211,
    "Quest: The Mechanic Station": 212,
    "Quest: A Stranger in Need": 213,
    "Quest: Palette Cleanser": 214,
    "Quest: A Farmer's Side Hustle": 215,
    "Quest: Home is Where Your Couch is": 216,
    "Quest: Lost and Found": 217,
    "Quest: The Warehouse": 218,
    "Quest: Wonk-Y business": 219,
    "Quest: Where's the Fire?": 220,
    "Quest: Built to Last": 221,
    "Quest: Down Below": 222,
    "Quest: The Mining Hub": 223,
    "Quest: The Vault": 224,
    "Quest: Deep Pockets": 225,
    "Quest: Rock and Loaded": 226,

    "Quest: Mysterious Signal": 227,
    "Quest: The Stench": 228,
    "Quest: Explosive Truth": 229,
    "Quest: One Last Ride": 230,
    "Quest: The Gyro-Core": 231,

    # Supply Quests
    "Supply The Farmers Tomato": 261,
    "Supply The Farmers Carrot": 262,
    "Supply The Farmers Redbeet": 263,
    "Supply The Farmers Redbeet 2nd Batch": 264,
    "Supply The Farmers Banana": 265,
    "Supply The Farmers Banana 2nd Batch": 266,
    "Supply The Farmers Blueberry": 267,
    "Supply The Farmers Orange": 268,
    "Supply The Farmers Broccoli": 269,
    "Supply The Farmers Pineapple": 270,

    # Side Quests
    "Build: Your First Car": 301,
    "Build: Your Nice Car": 302,
    "Build: Your Work Car": 303,
    "Build: Cardboard Munchies": 304,
    "Build: Just a Bot in a Cage": 305,

    # Farmer Quests
    "Build: A Place to Dump Your Scrap": 331,
    "Build: Any Which Way But Home": 332,
    "Build: Bee Like Me": 333,
    "Build: Cageball Rock": 334,
    "Build: Every Bot Looks Like a Nail": 335,
    "Build: Heart Of Corn": 336,
    "Build: Home is Where the Woc Is": 337,
    "Build: Home is Where You Go to Bed": 338,
    "Build: Make Some Noise": 339,
    "Build: Now the Flowers Will Grow": 340,
    "Build: The Important Meal": 341,
    "Build: The Pop Don't Stop": 342,

    # Scrapper Quests
    "Build: Building Bridges": 371,
    "Build: If You Can't Take the Heat": 372,
    "Build: Itty Bitty Ditty": 373,
    "Build: Onwards and Upwards": 374,
    "Build: Round She Goes": 375,
    "Build: Timber!": 376,

    # Hostile Bots
    "Green Totebot Kill": 401,
    "Red Totebot Kill": 402,
    "Blue Totebot Kill": 403,
    "Yellow Totebot Kill": 404,
    "Haybot Kill": 405,
    "Blue Tapebot Kill": 406,
    "Red Tapebot Kill": 407,
    "Green Tapebot Kill": 408,
    "Yellow Tapebot Kill": 409,
    "Farmbot Kill": 410,
    "Cablebot Kill": 411,
    "Minerbot Kill": 412,

    # Trader Sanity do 2 of each "resource" Found there. not sure if it does in early or normal region
    "Trader Sanity 1: Caged Farmers": 431,
    "Trader Sanity 2: Caged Farmers": 432,
    "Trader Sanity 3: Tomatoes": 433,
    "Trader Sanity 4: Tomatoes": 434,
    "Trader Sanity 5: Carrots": 435,
    "Trader Sanity 6: Carrots": 436,
    "Trader Sanity 7: Redbeets": 437,
    "Trader Sanity 8: Redbeets": 438,
    "Trader Sanity 9: Bananas": 439,
    "Trader Sanity 10: Bananas": 440,
    "Trader Sanity 11: Blueberries": 441,
    "Trader Sanity 12: Blueberries": 442,
    "Trader Sanity 13: Oranges": 443,
    "Trader Sanity 14: Oranges": 444,
    "Trader Sanity 15: Broccoli": 445,
    "Trader Sanity 16: Broccoli": 446,
    "Trader Sanity 17: Pineapples": 447,
    "Trader Sanity 18: Pineapples": 448,

    # Mining Hub Sanity
    "Mining Hub Sanity 1": 471,
    "Mining Hub Sanity 2": 472,
    "Mining Hub Sanity 3": 473,
    "Mining Hub Sanity 4": 474,
    "Mining Hub Sanity 5": 475,
    "Mining Hub Sanity 6": 476,
    "Mining Hub Sanity 7": 477,
    "Mining Hub Sanity 8": 478,
    "Mining Hub Sanity 9": 479,
    "Mining Hub Sanity 10": 480,
    "Mining Hub Sanity 11": 481,
    "Mining Hub Sanity 12": 482,
    "Mining Hub Sanity 13": 483,
    "Mining Hub Sanity 14": 484,
    "Mining Hub Sanity 15": 485,
    "Mining Hub Sanity 16": 486,
    "Mining Hub Sanity 17": 487,
    "Mining Hub Sanity 18": 488,
    "Mining Hub Sanity 19": 489,
    "Mining Hub Sanity 20": 490,
    "Mining Hub Sanity 21": 491,
    "Mining Hub Sanity 22": 492,
    "Mining Hub Sanity 23": 493,
    "Mining Hub Sanity 24": 494,
    "Mining Hub Sanity 25": 495,
    "Mining Hub Sanity 26": 496,

    # Garment Sanity
    "Garment Sanity 1": 521,
    "Garment Sanity 2": 522,
    "Garment Sanity 3": 523,
    "Garment Sanity 4": 524,
    "Garment Sanity 5": 525,
    "Garment Sanity 6": 526,
    "Garment Sanity 7": 527,
    "Garment Sanity 8": 528,
    "Garment Sanity 9": 529,
    "Garment Sanity 10": 530,
    "Garment Sanity 11": 531,
    "Garment Sanity 12": 532,
    "Garment Sanity 13": 533,
    "Garment Sanity 14": 534,
    "Garment Sanity 15": 535,
    "Garment Sanity 16": 536,
    "Garment Sanity 17": 537,
    "Garment Sanity 18": 538,
    "Garment Sanity 19": 539,
    "Garment Sanity 20": 540,
    "Garment Sanity 21": 541,
    "Garment Sanity 22": 542,
    "Garment Sanity 23": 543,
    "Garment Sanity 24": 544,
    "Garment Sanity 25": 545,
    "Garment Sanity 26": 546,
    "Garment Sanity 27": 547,
    "Garment Sanity 28": 548,
    "Garment Sanity 29": 549,
    "Garment Sanity 30": 550,

    # Initial Schematic Locations
    "Build: Paint Tool": 601,
    "Build: Weld Tool": 602,
    "Build: Cardboard Block": 603,
    "Build: Wood Block Level 1": 604,
    "Build: Wood Block Level 2": 605,
    "Build: Metal Block Level 1": 606,
    "Build: Metal Block Level 2": 607,
    "Build: Sand Block": 608,
    "Build: Concrete Block Level 1": 609,
    "Build: Concrete Block Level 2": 610,
    "Build: Glass Block": 611,
    "Build: Button": 612,
    "Build: Sport Suspension": 613,
    "Build: Off-Road Suspension": 614,
    "Build: Gas Engine": 615,
    "Build: Driver's Seat": 616,
    "Build: Seat": 617,
    "Build: Controller": 618,
    "Build: Small Digital Sign": 619,
    "Build: Medium Digital Sign": 620,
    "Build: Large Digital Sign": 621,
    "Build: Radio": 622,
    "Build: Horn": 623,
    "Build: Scrap Chest": 624,
    "Build: Small Chest": 625,
    "Build: Vacuum Pump": 626,
    "Build: Vacuum Pipe": 627,
    "Build: Vacuum Pipe Corner": 628,
    "Build: Vacuum Pipe T": 629,
    "Build: Water Bucket": 630,
    "Build: Soil Bag": 631,
    "Build: Water": 632,
    "Build: Chemical": 633,
    "Build: Crude Oil": 634,
    "Build: Glue": 635,
    "Build: Paint Ammo": 636,
    "Build: Ember": 637,
    "Build: Wheel": 638,
    "Build: Big Wheel": 639,
    "Build: Beacon": 640,
    "Build: Headlight": 641,
    "Build: Solid Net Block": 642,
    "Build: Small Pipe Short": 643,
    "Build: Small Pipe Long": 644,
    "Build: Small Pipe Bend": 645,
    "Build: Small Pipe Tee": 646,
    "Build: Small Pipe Corner": 647,
    "Build: Small Pipe Four Way": 648,
    "Build: Small Pipe Four Way Tee": 649,
    "Build: Small Pipe Five Way": 650,
    "Build: Small Pipe Six Way": 651,
    "Build: Large Windshield": 652,
    "Build: Small Windshield": 653,

    # Schematic Boxes
    "Steel Pallet Schematic": 701,
    "Duct Long Schematic": 702,
    "Industrial Beam Four Way Schematic": 703,
    "Small Narrow Warehouse Ramp Schematic": 704,
    "Valve Schematic": 705,
    "Wires Long Schematic": 706,
    "Stop Sign Schematic": 707,
    "Giant Pipe Glass Long Schematic": 708,
    "Pipe Long Schematic": 709,
    "Berry BillBoard Schematic": 710,
    "Large Pipe Join Schematic": 711,
    "Scaffold Frame Schematic": 712,
    "Ventilation Grid Schematic": 713,
    "Water Dispenser Schematic": 714,
    "Shack Roof Schematic": 715,
    "Concrete Small Barrier Schematic": 716,
    "Mop Set Schematic": 717,
    "Carpet Roll Schematic": 718,
    "Window Schematic": 719,
    "Warehouse Sink Schematic": 720,
    "Encryptor Holder Schematic": 721,
    "Broken Concrete Large Schematic": 722,
    "Open Plant Container Schematic": 723,
    "Warehouse Crate Schematic": 724,
    "Stand Support Center Schematic": 725,
    "Window With Curtains Schematic": 726,
    "Air Conditioner Schematic": 727,
    "Grass Container Schematic": 728,
    "Beware Farmbots Sign Schematic": 729,
    "Large Support Structure Schematic": 730,
    "Totebot Head: Bass, Schematic": 731,
    "Warehouse Wide Spotlight Schematic": 732,
    "Giant Pipe Glass Corner Schematic": 733,
    "Large Pipe Corner Schematic": 734,
    "Frame Beam Corner Schematic": 735,
    "Banana Box Schematic": 736,
    "Ship Blinds Schematic": 737,
    "Office Table A Schematic": 738,
    "Exit Sign Schematic": 739,
    "Generator Pipe Tee Schematic": 740,
    "Hollow Concrete Schematic": 741,
    "Totebot Head: Blip, Schematic": 742,
    "Satellite Dish Schematic": 743,
    "Stand Support Schematic": 744,
    "Packing Lamp Schematic": 745,
    "I-Beam Holder Schematic": 746,
    "Staircase Baluster Schematic": 747,
    "Traffic Cone Schematic": 748,
    "Office Chair Base Schematic": 749,
    "Scrap Cube Schematic": 750,
    "Warehouse Ventilation Mount": 751,
    "Large Taperoll Schematic": 752,
    "Hard Work Sign Schematic": 753,
    "Man Sign Schematic": 754,
    "Net Fence Schematic": 755,
    "Sale Sign Schematic": 756,
    "Herbs Pot Schematic": 757,
    "Generator Coil Corner Schematic": 758,
    "Cup Holder Schematic": 759,
    "Haystack Schematic": 760,
    "Scaffold Pallet Ramp Schematic": 761,
    "Fresh Neon Sign Schematic": 762,
    "Concrete Pillar Schematic": 763,
    "Crane Loading Floor Schematic": 764,
    "Staircase Railing Join Schematic": 765,
    "Small Support Structure Schematic": 766,
    "Shack Wall Schematic": 767,
    "Tubes Long Schematic": 768,
    "Elevator Sign Schematic": 769,
    "Metal Storage Corner C Schematic": 770,
    "Warehouse Brick Lamp Schematic": 771,
    "Skull Sign Schematic": 772,
    "I-Beam Corner Schematic": 773,
    "Cash Register Schematic": 774,
    "Net Frame Schematic": 775,
    "Large Pipe Extension Schematic": 776,
    "Wires Bend Schematic": 777,
    "Executive Office Chair Foot Schematic": 778,
    "Support Structure Schematic": 779,
    "Trigger Frame Schematic": 780,
    "Corner Brace Schematic": 781,
    "Arrow Sign Schematic": 782,
    "Power Generator Side Schematic": 783,
    "Industrial Beam Corner Schematic": 784,
    "Encryptor Frame Beam Schematic": 785,
    "Small Warehouse Ramp Schematic": 786,
    "Encryptor Frame Top Schematic": 787,
    "Office Table Leg Schematic": 788,
    "Bathtub Schematic": 789,
    "Sink Schematic": 790,
    "Power Station Schematic": 791,
    "Large Pipe Compressor Schematic": 792,
    "Fan Blade Cap Schematic": 793,
    "Giant Pipe Corner Schematic": 794,
    "Industrial Beam Corner Bend Schematic": 795,
    "Sound Isolation Large Schematic": 796,
    "Metal Storage Support Schematic": 797,
    "Wood Freight Crate Schematic": 798,
    "Crane Leg Schematic": 799,
    "Support Pillar Stand Schematic": 800,
    "Warehouse Ventilation Long Schematic": 801,
    "Ship Light Schematic": 802,
    "Warehouse Sign Schematic": 803,
    "Office Table B Schematic": 804,
    "Large Pipe Cap Schematic": 805,
    "Bathroom Stall Door Schematic": 806,
    "Totebot Head: Percussion, Schematic": 807,
    "Long I-Beam Schematic": 808,
    "Office Chair Schematic": 809,
    "Sickle Down Billboard Schematic": 810,
    "Packing Table Schematic": 811,
    "Pipe Corner Schematic": 812,
    "Net Frame Hatch Schematic": 813,
    "Metal Storage Floor Schematic": 814,
    "Square Window Schematic": 815,
    "Large Pipe Long Schematic": 816,
    "Crane Top Schematic": 817,
    "U-Beam Schematic": 818,
    "Small Rectangular Window Schematic": 819,
    "Holder Support Leg Base Schematic": 820,
    "Sunshake Vending Machine Schematic": 821,
    "Calendar Schematic": 822,
    "Scrap Beam Schematic": 823,
    "Generator A Schematic": 824,
    "Scrap Canister Frame Schematic": 825,
    "Warehouse Square Light Schematic": 826,
    "Window With Blinds Schematic": 827,
    "Ship Shelf Schematic": 828,
    "Large Narrow Warehouser Ramp Schematic": 829,
    "Industrial Beam Short Schematic": 830,
    "Cement Mix Schematic": 831,
    "Staircase Ramp Schematic": 832,
    "Giant Pipe Schematic": 833,
    "Tubes Short Schematic": 834,
    "Rounded Frame Corner Schematic": 835,
    "Old Restroom Mirror Schematic": 836,
    "Large Pipe Mount Schematic": 837,
    "Metal Storage Ramp Schematic": 838,
    "Ship Ceiling Ventilation Schematic": 839,
    "Giant Pipe Holder Schematic": 840,
    "Generator Tank Schematic": 841,
    "Large Tank Schematic": 842,
    "Sound Isolation Small Schematic": 843,
    "Warehouse Spotlight Schematic": 844,
    "Fuse Box Schematic": 845,
    "Scrap Stair Schematic": 846,
    "Table Support Schematic": 847,
    "Fan Base Schematic": 848,
    "Metal Column Schematic": 849,
    "Wood Stairs Schematic": 850,
    "Wires Short Schematic": 851,
    "Banner Holder Schematic": 852,
    "Duct Join Schematic": 853,
    "Concave Wedge Schematic": 854,
    "Steel Support Bracket Schematic": 855,
    "Holder Support Leg Schematic": 856,
    "Construction Zone Sign Schematic": 857,
    "Unfolded Grow Box Schematic": 858,
    "Wrapping Roll Schematic": 859,
    "Ventilation Frame Schematic": 860,
    "Hay Bale Schematic": 861,
    "Old Fruit Stand Schematic": 862,
    "Large Rectangular Window Schematic": 863,
    "Warehouse Ventilation Short Schematic": 864,
    "Office Sign Schematic": 865,
    "Big Pot Schematic": 866,
    "Generator C Schematic": 867,
    "Wood Cable Spool Schematic": 868,
    "Warehouse Fluorescent Light Schematic": 869,
    "Road Sign Base Schematic": 870,
    "Broken Clock Schematic": 871,
    "Blueberry Juice Cylinder Schematic": 872,
    "Beetroot Box Schematic": 873,
    "Large Warehouse Ramp Schematic": 874,
    "Generator Coil Segment Schematic": 875,
    "Vegetable Box Schematic": 876,
    "Baby Duck Statuette Schematic": 877,
    "Scaffold Plastic Wall Schematic": 878,
    "Frame Beam Short Schematic": 879,
    "Giant Pipe Tee Schematic": 880,
    "Staircase Short Railing Schematic": 881,
    "Small Taperolls Schematic": 882,
    "Generator Pipe Long Schematic": 883,
    "Warehouse Spot Small Schematic": 884,
    "Staircase Long Railing Schematic": 885,
    "Generator Pipe Corner Schematic": 886,
    "Large Pipe Short Schematic": 887,
    "Oily Toilet Seat Schematic": 888,
    "Generator Pipe Short Schematic": 889,
    "Short I-Beam Schematic": 890,
    "Scaffold Plank Schematic": 891,
    "Utility Sign Schematic": 892,
    "Tubes Join Schematic": 893,
    "Small Potted Plant Schematic": 894,
    "Unfolded Banana Box Schematic": 895,
    "Farmer Target Schematic": 896,
    "Fruit Box Schematic": 897,
    "Concrete Small Foundation Schematic": 898,
    "Orange Box Schematic": 899,
    "Metal Window Schematic": 900,
    "Generator B Schematic": 901,
    "Wood Freight Shell Schematic": 902,
    "Shelf Support Schematic": 903,
    "Crane Panel Schematic": 904,
    "Tubes Corner Schematic": 905,
    "File Cabinet Schematic": 906,
    "Encryptor Base Schematic": 907,
    "Scaffold Ledger Schematic": 908,
    "Metal Storage Corner A Schematic": 909,
    "Crane Hook Schematic": 910,
    "Giant Pipe Bracer Schematic": 911,
    "Executive Office Chair Schematic": 912,
    "Caution Sign Schematic": 913,
    "Stand Support A Schematic": 914,
    "Duct Short Schematic": 915,
    "Warehouse Ventilation Corner Schematic": 916,
    "Mattress Schematic": 917,
    "Pipe Join Schematic": 918,
    "Carpet Spool Holder Schematic": 919,
    "Totebot Head: Synth, Schematic": 920,
    "Tomato Juice Cylinder Schematic": 921,
    "Packing Table Holder Schematic": 922,
    "Storage Sign Schematic": 923,
    "Staircase Banister Schematic": 924,
    "Broken Microwave Schematic": 925,
    "Welcome Sign Schematic": 926,
    "Shack Awning Schematic": 927,
    "Danger Sign Schematic": 928,
    "Standard Box Schematic": 929,
    "Crane Wheel Schematic": 930,
    "Metal Storage Corner B Schematic": 931,
    "Concrete Big Foundation Schematic": 932,
    "Base Extension Schematic": 933,
    "Tall Shelf Support Schematic": 934,
    "Shelf Schematic": 935,
    "Frame Beam Light Schematic": 936,
    "Encryptor Base Plate Schematic": 937,
    "Udder Decoration Schematic": 938,
    "Do Not Enter Sign Schematic": 939,
    "Satellite Reflector Disc Schematic": 940,
    "Toilet Paper Schematic": 941,
    "Packing Sign Schematic": 942,
    "Tower Pole Schematic": 943,
    "Concrete Big Barrier Schematic": 944,
    "Potted Vine Plant Schematic": 945,
    "Scrap Barrier Schematic": 946,
    "Warehouse Wall Light Schematic": 947,
    "Shack Light Schematic": 948,
    "Crane Hook Block Schematic": 949,
    "Metal Storage Handle Schematic": 950,
    "Water Tank Schematic": 951,
    "Scaffolding Step Schematic": 952,
    "Large Metal Storage Lamp Schematic": 953,
    "Paint Bucket Schematic": 954,
    "Crane Cable Roll Schematic": 955,
    "Small Steel Bracket Schematic": 956,
    "Staircase Wedge Schematic": 957,
    "Main Humidifier Schematic": 958,
    "Concrete Block Mould Schematic": 959,
    "Potted Blooming Cactus Schematic": 960,
    "Potted Blue Flower Schematic": 961,
    "Small Tank Schematic": 962,
    "Shelf Pillar Schematic": 963,
    "Handle Schematic": 964,
    "Generator E Schematic": 965,
    "Fan Blade Schematic": 966,
    "Generator Pipe Four Way Schematic": 967,
    "Wires Concave Bend Schematic": 968,
    "Banner Schematic": 969,
    "Onion Box Schematic": 970,
    "Industrial Beam End Schematic": 971,
    "Metal Support Schematic": 972,
    "Unfolded Onion Box Schematic": 973,
    "Mug Schematic": 974,
    "Metal Storage Beam Schematic": 975,
    "Nut Schematic": 976,
    "Screw Schematic": 977,
    "Mannequin Boot Schematic": 978,
    "Falling Objects Sign Schematic": 979,
    "Shack Half Wall Schematic": 980,
    "Mannequin Hand Schematic": 981,
    "Wooden Crate Schematic": 982,
    "Slippery Surface Sign Schematic": 983,
    "Kitchen Counter Schematic": 984,
    "Duct End Schematic": 985,
    "License Plate Schematic": 986,
    "Pipe Short Schematic": 987,
    "Traffic Sign Schematic": 988,
    "Staircase Landing Schematic": 989,
    "Maintenance Ship Door Schematic": 990,
    "Tower Pole Top Schematic": 991,
    "Open Sign Schematic": 992,
    "Paper Stack Schematic": 993,
    "Duct Holder Schematic": 994,
    "Toilet Schematic": 995,
    "Pillow Schematic": 996,
    "Potted Seed Plant Schematic": 997,
    "Barrier Stand Schematic": 998,
    "Broken Concrete Medium Schematic": 999,
    "Broken Concrete Small Schematic": 1000,
    "Locker Schematic": 1001,
    "Plant Container Schematic": 1002,
    "Industrial Beam Long Schematic": 1003,
    "Shack Shade Sails Schematic": 1004,
    "Cubicle Wall Schematic": 1005,
    "Plunger Schematic": 1006,
    "Farmbot Target Schematic": 1007,
    "Potted Cactus Schematic": 1008,
    "Metallic Tube Straight Schematic": 1009,
    "Produce Billboard Schematic": 1010,
    "Frame Beam End Schematic": 1011,
    "Metallic Tube Bend Schematic": 1012,
    "Crane Body Schematic": 1013,
    "Pack Instructions Sign Schematic": 1014,
    "Staircase Step Schematic": 1015,
    "Warehouse Ventilation Tee Schematic": 1016,
    "Frame Beam Long Schematic": 1017,
    "Industrial Beam Crossing Schematic": 1018,
    "Fridge Schematic": 1019,
    "Metallic Tube Schematic": 1020,
    "Medium Tank Schematic": 1021,
    "Construction Pallet Schematic": 1022,
    "Stacked Crates Schematic": 1023,
    "Women Sign Schematic": 1024,
    "Recycling Bin Schematic": 1025,
    "Generator D Schematic": 1026,
    "Potted Plant Schematic": 1027,
    "Work Light Schematic": 1028,
    "Stand Support Base Schematic": 1029,
    "Generator Pipe Holder Schematic": 1030,
    "Holder Support Bend Schematic": 1031,
    "Reflector Antenna Schematic": 1032,
    "Warehouse Ventilation Drum Schematic": 1033,
    "Antenna Schematic": 1034,
    "Cucumber Box Schematic": 1035,
    "Stand Support Long Schematic": 1036,
    "Support Pillar Schematic": 1037,
    "I-Beam End Schematic": 1038,
    "Wood Box Schematic": 1039,
    "Wires Convex Bend Schematic": 1040,
    "Duct Corner Schematic": 1041,
    "Carrot Box Schematic": 1042,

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

    metal1 = world.get_region("Metal 1")
    metal2 = world.get_region("Metal 2")
    metal3 = world.get_region("Metal 3")
    wood1 = world.get_region("Wood 1")
    wood2 = world.get_region("Wood 2")
    wood3 = world.get_region("Wood 3")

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


    ship_locations = get_location_names_with_ids([
        "Build: Scrap Gas Engine",
        "Build: Scrap Driver's Seat",
        "Build: Scrap Seat",
        "Build: Scrap Wheel",
        "Build: Bearing",
        "Build: Connect Tool",
        "Build: Switch",
        "Build: Gasoline",
        "Build: Portable Craftbot",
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
        tomato_locations = get_location_names_with_ids(["Supply The Farmers Tomato"])
        tomato.add_locations(tomato_locations, ScrapMechanicLocation)

        carrot_locations = get_location_names_with_ids(["Supply The Farmers Carrot"])
        carrot.add_locations(carrot_locations, ScrapMechanicLocation)

        redbeet_locations = get_location_names_with_ids(["Supply The Farmers Redbeet"])
        redbeet.add_locations(redbeet_locations, ScrapMechanicLocation)

        banana_locations = get_location_names_with_ids(["Supply The Farmers Banana"])
        banana.add_locations(banana_locations, ScrapMechanicLocation)

        blueberry_locations = get_location_names_with_ids(["Supply The Farmers Blueberry"])
        blueberry.add_locations(blueberry_locations, ScrapMechanicLocation)

        orange_locations = get_location_names_with_ids(["Supply The Farmers Orange"])
        orange.add_locations(orange_locations, ScrapMechanicLocation)

        broccoli_locations = get_location_names_with_ids(["Supply The Farmers Broccoli"])
        broccoli.add_locations(broccoli_locations, ScrapMechanicLocation)

        pineapple_locations = get_location_names_with_ids(["Supply The Farmers Pineapple"])
        pineapple.add_locations(pineapple_locations, ScrapMechanicLocation)

        #"Supply The Farmers Redbeet 2nd Batch" Find what's up with these
        #"Supply The Farmers Banana 2nd Batch"


    if world.options.SideQuestSanity:
        sidequests = world.get_region("Side Quests")

        sidequests_locations = get_location_names_with_ids([
            "Build: Your First Car",
            "Build: Your Nice Car",
            "Build: Your Work Car",
            "Build: Cardboard Munchies",
            "Build: Just a Bot in a Cage"
        ])
        sidequests.add_locations(sidequests_locations, ScrapMechanicLocation)


    if world.options.FarmerQuestSanity:
        farmquest = world.get_region("Farmer Quests")

        farmquest_locations = get_location_names_with_ids([
            "Build: A Place to Dump Your Scrap",
            "Build: Any Which Way But Home",
            "Build: Bee Like Me",
            "Build: Cageball Rock",
            "Build: Every Bot Looks Like a Nail",
            "Build: Heart Of Corn",
            "Build: Home is Where the Woc Is",
            "Build: Home is Where You Go to Bed",
            "Build: Make Some Noise",
            "Build: Now the Flowers Will Grow",
            "Build: The Important Meal",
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
            "Build: Timber!",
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
        trader_locations = get_location_names_with_ids([
            "Trader Sanity 1: Caged Farmers",
            "Trader Sanity 2: Caged Farmers",
        ])
        trader.add_locations(trader_locations, ScrapMechanicLocation)

        trader_tomato_locations = get_location_names_with_ids([
            "Trader Sanity 3: Tomatoes",
            "Trader Sanity 4: Tomatoes",
        ])
        tomato.add_locations(trader_tomato_locations, ScrapMechanicLocation)

        trader_carrot_locations = get_location_names_with_ids([
            "Trader Sanity 5: Carrots",
            "Trader Sanity 6: Carrots",
        ])
        carrot.add_locations(trader_carrot_locations, ScrapMechanicLocation)

        trader_redbeet_locations = get_location_names_with_ids([
            "Trader Sanity 7: Redbeets",
            "Trader Sanity 8: Redbeets",
        ])
        redbeet.add_locations(trader_redbeet_locations, ScrapMechanicLocation)

        trader_banana_locations = get_location_names_with_ids([
            "Trader Sanity 9: Bananas",
            "Trader Sanity 10: Bananas",
        ])
        banana.add_locations(trader_banana_locations, ScrapMechanicLocation)

        trader_blueberry_locations = get_location_names_with_ids([
            "Trader Sanity 11: Blueberries",
            "Trader Sanity 12: Blueberries",
        ])
        blueberry.add_locations(trader_blueberry_locations, ScrapMechanicLocation)

        trader_orange_locations = get_location_names_with_ids([
            "Trader Sanity 13: Oranges",
            "Trader Sanity 14: Oranges",
        ])
        orange.add_locations(trader_orange_locations, ScrapMechanicLocation)

        trader_broccoli_locations = get_location_names_with_ids([
            "Trader Sanity 15: Broccoli",
            "Trader Sanity 16: Broccoli",
        ])
        broccoli.add_locations(trader_broccoli_locations, ScrapMechanicLocation)

        trader_pineapple_locations = get_location_names_with_ids([
            "Trader Sanity 17: Pineapples",
            "Trader Sanity 18: Pineapples",
        ])
        pineapple.add_locations(trader_pineapple_locations, ScrapMechanicLocation)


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
            "Build: Glue",
            "Build: Paint Ammo",
            "Build: Ember",
            "Build: Wheel",
            "Build: Big Wheel",
            "Build: Beacon",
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






