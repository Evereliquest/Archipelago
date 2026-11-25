from .bases import TeardownTestBase


class BasicTestLogic(TeardownTestBase):
    # The world will have the options you specified and default that you don't
    options = {
        "CampaignSelection": "Base Campaign",
        "GoalSelection": "Missions Goal, Campaigns Goal, Items Goal",
        "MissionAmount": 30,
        "CampaignAmount": 1,
        "ItemPercentage": 80,
        "FastGoal": True,

        "StartingTool": True,
        "AmountTools": 3,
        "StartingLevel": True,
        "AmountLevels": 1,
        "OptionalObjectives": True,

        "ToolUpgrades": True,
        "BundleTrack": False,
        "ValuableSanity": False,

        "TimeValuableSanity": False,

    }
