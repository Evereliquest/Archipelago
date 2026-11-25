from .bases import TeardownTestBase


class BasicTestLogic(TeardownTestBase):
    # The world will have the options you specified and default that you don't
    options = {
        "CampaignSelection": "Time Campers",
        "GoalSelection": "Missions Goal",
        "MissionAmount": 9,
        "CampaignAmount": 1,
        "ItemPercentage": 80,
        "FastGoal": False,

        "StartingTool": True,
        "AmountTools": 1,
        "StartingLevel": True,
        "AmountLevels": 1,
        "OptionalObjectives": False,

        "ToolUpgrades": False,
        "BundleTrack": False,
        "ValuableSanity": False,

        "TimeValuableSanity": False,

    }
