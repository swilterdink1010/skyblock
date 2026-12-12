UPGRADE_TYPES = ["speed", "multi_drop", "fuel_cap", "organic_matter_cap", "cost_reduction", "speed_attribute",]
UPGRADE_NAMES = {
    "speed": "Composter Speed", 
    "multi_drop": "Multi Drop", 
    "fuel_cap": "Fuel Cap", 
    "organic_matter_cap": "Organic Matter Cap", 
    "cost_reduction": "Cost Reduction", 
    "speed_attribute": "Compost Speed Attribute Level",
}
UPGRADE_NAMES_MARKDOWN = {
    "speed": ":red[Composter Speed]", 
    "multi_drop": ":blue[Multi Drop]", 
    "fuel_cap": ":green[Fuel Cap]", 
    "organic_matter_cap": ":yellow[Organic Matter Cap]", 
    "cost_reduction": ":orange[Cost Reduction]", 
    "speed_attribute": ":violet[Compost Speed Attribute Level]",
}

ATTRIBUTE_RARITIES = ["common", "uncommon", "rare", "epic", "legendary"]

UPGRADE_BASE = {
    "speed": 1,
    "multi_drop": 1,
    "fuel_cap": 100000,
    "organic_matter_cap": 40000,
    "cost_reduction": 0,
    "speed_attribute": 1,
}

UPGRADE_INCREASES = {
    "speed": 0.2,
    "multi_drop": 0.03,
    "fuel_cap": 30000,
    "organic_matter_cap": 30000,
    "cost_reduction": 0.01,
    "speed_attribute": 0.01,
}

UPGRADE_CAP = {
    "speed": 25,
    "multi_drop": 25,
    "fuel_cap": 25,
    "organic_matter_cap": 25,
    "cost_reduction": 25,
    "speed_attribute": 10,
}

ATTRIBUTE_STACKS_PER_LEVEL = {
    "common": [1, 3, 5, 6, 7, 8, 10, 14, 18, 24],
    "uncommon": [1, 2, 3, 4, 5, 6, 7, 8, 12, 16],
    "rare": [1, 2, 3, 3, 4, 4, 5, 6, 8, 12],
    "epic": [1, 1, 2, 2, 3, 3, 4, 4, 5, 7],
    "legendary": [1, 1, 1, 2, 2, 2, 3, 3, 4, 5],
}

ORGANIC_MATTER_SOURCES = {
    "CROPIE": {
        "pretty_print": "Cropie",
        "value": 2500,
    },
    "SQUASH": {
        "pretty_print": "Squash",
        "value": 10000,
    },
    "FERMENTO": {
        "pretty_print": "Fermento",
        "value": 20000,
    },
    "CONDENSED_FERMENTO": {
        "pretty_print": "Condensed Fermento",
        "value": 180000,
    },
    "HELIANTHUS": {
        "pretty_print": "Helianthus",
        "value": 30000,
    },
    "CONDENSED_HELIANTHUS": {
        "pretty_print": "Condensed Helianthus",
        "value": 270000,
    },
    "FLOWERING_BOUQUET": {
        "pretty_print": "Flowering Bouquet",
        "value": 6000,
    },
    "FINE_FLOUR": {
        "pretty_print": "Fine Flour",
        "value": 150,
    },
    "WHEAT": {
        "pretty_print": "Wheat",
        "value": 1,
    },
    "ENCHANTED_BREAD": {
        "pretty_print": "Enchanted Bread",
        "value": 60,
    },
    "ENCHANTED_WHEAT": {
        "pretty_print": "Enchanted Wheat",
        "value": 160,
    },
    "ENCHANTED_HAY_BALE": {
        "pretty_print": "Enchanted Hay Bale",
        "value": 25600,
    },
    "SEEDS": {
        "pretty_print": "Seeds",
        "value": 1,
    },
    "ENCHANTED_SEEDS": {
        "pretty_print": "Enchanted Seeds",
        "value": 160,
    },
    "BOX_OF_SEEDS": {
        "pretty_print": "Box of Seeds",
        "value": 25600,
    },
    "CARROT_ITEM": {
        "pretty_print": "Carrot",
        "value": 0.29,
    },
    "ENCHANTED_CARROT": {
        "pretty_print": "Enchanted Carrot",
        "value": 46.4,
    },
    "ENCHANTED_GOLDEN_CARROT": {
        "pretty_print": "Enchanted Golden Carrot",
        "value": 5939.2,
    },
    "POTATO_ITEM": {
        "pretty_print": "Potato",
        "value": 0.33,
    },
    "POISONOUS_POTATO": {
        "pretty_print": "Poisonous Potato",
        "value": 0.33,
    },
    "ENCHANTED_POTATO": {
        "pretty_print": "Enchanted Potato",
        "value": 52.8,
    },
    "ENCHANTED_POISONOUS_POTATO": {
        "pretty_print": "Enchanted Poisonous Potato",
        "value": 52.8,
    },
    "ENCHANTED_BAKED_POTATO": {
        "pretty_print": "Enchanted Baked Potato",
        "value": 8448,
    },
    "PUMPKIN": {
        "pretty_print": "Pumpkin",
        "value": 1,
    },
    "ENCHANTED_PUMPKIN": {
        "pretty_print": "Enchanted Pumpkin",
        "value": 160,
    },
    "POLISHED_PUMPKIN": {
        "pretty_print": "Polished Pumpkin",
        "value": 25600,
    },
    "MELON": {
        "pretty_print": "Melon Slice",
        "value": 0.2,
    },
    "MELON_BLOCK": {
        "pretty_print": "Melon",
        "value": 1.8,
    },
    "ENCHANTED_MELON": {
        "pretty_print": "Enchanted Melon Slice",
        "value": 32,
    },
    "ENCHANTED_MELON_BLOCK": {
        "pretty_print": "Enchanted Melon",
        "value": 5120,
    },
    "RED_MUSHROOM": {
        "pretty_print": "Red Mushroom",
        "value": 1,
    },
    "HUGE_MUSHROOM_2": {
        "pretty_print": "Red Mushroom Block",
        "value": 9,
    },
    "ENCHANTED_RED_MUSHROOM": {
        "pretty_print": "Enchanted Red Mushroom",
        "value": 160,
    },
    "ENCHANTED_HUGE_MUSHROOM_2": {
        "pretty_print": "Enchanted Red Mushroom Block",
        "value": 5184,
    },
    "BROWN_MUSHROOM": {
        "pretty_print": "Brown Mushroom",
        "value": 1,
    },
    "HUGE_MUSHROOM_1": {
        "pretty_print": "Brown Mushroom Block",
        "value": 9,
    },
    "ENCHANTED_BROWN_MUSHROOM": {
        "pretty_print": "Enchanted Brown Mushroom",
        "value": 160,
    },
    "ENCHANTED_HUGE_MUSHROOM_1": {
        "pretty_print": "Enchanted Brown Mushroom Block",
        "value": 5184,
    },
    "INK_SACK:3": {
        "pretty_print": "Cocoa Beans",
        "value": 0.4,
    },
    "ENCHANTED_COCOA": {
        "pretty_print": "Enchanted Cocoa Bean",
        "value": 64,
    },
    "CACTUS": {
        "pretty_print": "Cactus",
        "value": 0.5,
    },
    "ENCHANTED_CACTUS_GREEN": {
        "pretty_print": "Enchanted Cactus Green",
        "value": 80,
    },
    "ENCHANTED_CACTUS": {
        "pretty_print": "Enchanted Cactus",
        "value": 12800,
    },
    "SUGAR_CANE": {
        "pretty_print": "Sugar Cane",
        "value": 0.5,
    },
    "ENCHANTED_SUGAR": {
        "pretty_print": "Enchanted Sugar",
        "value": 80,
    },
    "ENCHANTED_PAPER": {
        "pretty_print": "Enchanted Paper",
        "value": 96,
    },
    "ENCHANTED_SUGAR_CANE": {
        "pretty_print": "Enchanted Sugar Cane",
        "value": 12800,
    },
    "NETHER_STALK": {
        "pretty_print": "Nether Wart",
        "value": 0.33,
    },
    "ENCHANTED_NETHER_STALK": {
        "pretty_print": "Enchanted Nether Wart",
        "value": 52.8,
    },
    "MUTANT_NETHER_STALK": {
        "pretty_print": "Mutant Nether Wart",
        "value": 8448,
    },
}

FUEL_SOURCES = {
    "ENCHANTED_DANDELION": {
        "pretty_print": "Enchanted Dandelion",
        "value": 360,
    },
    "ENCHANTED_POPPY": {
        "pretty_print": "Enchanted Poppy",
        "value": 1024,
    },
    "BIOFUEL": {
        "pretty_print": "Biofuel",
        "value": 3000,
        "cost": 5000,
    },
    "VOLTA": {
        "pretty_print": "Volta",
        "value": 10000,
    },
    "OIL_BARREL": {
        "pretty_print": "Oil Barrel",
        "value": 10000,
    },
    "CLAW_FOSSIL": {
        "pretty_print": "Claw Fossil",
        "value": 50000,
    },
    "CLUBBED_FOSSIL": {
        "pretty_print": "Clubbed Fossil",
        "value": 50000,
    },
    "FOOTPRINT_FOSSIL": {
        "pretty_print": "Footprint Fossil",
        "value": 50000,
    },
    "SPINE_FOSSIL": {
        "pretty_print": "Spine Fossil",
        "value": 50000,
    },
    "TUSK_FOSSIL": {
        "pretty_print": "Tusk Fossil",
        "value": 50000,
    },
    "UGLY_FOSSIL": {
        "pretty_print": "Ugly Fossil",
        "value": 50000,
    },
    "WEBBED_FOSSIL": {
        "pretty_print": "Webbed Fossil",
        "value": 50000,
    },
    "SUNFLOWER_OIL": {
        "pretty_print": "Sunflower Oil",
        "value": 20000,
    },
    "ENCHANTED_SUNFLOWER": {
        "pretty_print": "Sunflower Oil (Crafted)",
        "count": 9,
        "value": 20000,
    },
    "COALROOT": {
        "pretty_print": "Coalroot",
        "value": 5000,
    },
}

UPGRADE_SOURCES = {
    "ENCHANTED_WHEAT": {
        "pretty_print": "Enchanted Wheat",
    },
    "ENCHANTED_HAY_BALE": {
        "pretty_print": "Enchanted Hay Bale",
    },
    "ENCHANTED_GOLDEN_CARROT": {
        "pretty_print": "Enchanted Golden Carrot",
    },
    "ENCHANTED_BAKED_POTATO": {
        "pretty_print": "Enchanted Baked Potato",
    },
    "ENCHANTED_PUMPKIN": {
        "pretty_print": "Enchanted Pumpkin",
    },
    "POLISHED_PUMPKIN": {
        "pretty_print": "Polished Pumpkin",
    },
    "ENCHANTED_SUGAR_CANE": {
        "pretty_print": "Enchanted Sugar Cane",
    },
    "ENCHANTED_MELON_BLOCK": {
        "pretty_print": "Enchanted Melon",
    },
    "ENCHANTED_CACTUS": {
        "pretty_print": "Enchanted Cactus",
    },
    "ENCHANTED_COOKIE": {
        "pretty_print": "Enchanted Cookie",
    },
    "ENCHANTED_BROWN_MUSHROOM": {
        "pretty_print": "Enchanted Brown Mushroom",
    },
    "ENCHANTED_HUGE_MUSHROOM_1": {
        "pretty_print": "Enchanted Brown Mushroom Block",
    },
    "ENCHANTED_HUGE_MUSHROOM_2": {
        "pretty_print": "Enchanted Red Mushroom Block",
    },
    "MUTANT_NETHER_STALK": {
        "pretty_print": "Mutant Nether Wart",
    },
    "CROPIE": {
        "pretty_print": "Cropie",
    },
    "SQUASH": {
        "pretty_print": "Squash",
    },
    "FERMENTO": {
        "pretty_print": "Fermento",
    },
    "CONDENSED_FERMENTO": {
        "pretty_print": "Condensed Fermento",
    },
    "SHARD_BAYOU_SLUDGE": {
        "pretty_print": "Bayou Sludge Shard",
    },
}

BASE_CRAFT_TIME = 600 # seconds

BASE_FUEL_COST = 2000 # per craft
BASE_ORGANIC_MATTER_COST = 4000 # per craft

UPGRADE_USES_GENERAL = {
    "speed": True,
    "multi_drop": True,
    "fuel_cap": True,
    "organic_matter_cap": True,
    "cost_reduction": True,
    "speed_attribute": False,
}

UPGRADE_COST = {
    "general": [
        {
            "copper": 100,
            "count": 0,
            "id": "CROPIE",
        },
        {
            "copper": 150,
            "count": 0,
            "id": "CROPIE",
        },
        {
            "copper": 200,
            "count": 0,
            "id": "CROPIE",
        },
        {
            "copper": 250,
            "count": 0,
            "id": "CROPIE",
        },
        {
            "copper": 300,
            "count": 0,
            "id": "CROPIE",
        },
        {
            "copper": 350,
            "count": 0,
            "id": "CROPIE",
        },
        {
            "copper": 400,
            "count": 0,
            "id": "CROPIE",
        },
        {
            "copper": 500,
            "count": 3,
            "id": "CROPIE",
        },
        {
            "copper": 600,
            "count": 6,
            "id": "CROPIE",
        },
        {
            "copper": 700,
            "count": 12,
            "id": "CROPIE",
        },
        {
            "copper": 800,
            "count": 24,
            "id": "CROPIE",
        },
        {
            "copper": 900,
            "count": 48,
            "id": "CROPIE",
        },
        {
            "copper": 1000,
            "count": 96,
            "id": "CROPIE",
        },
        {
            "copper": 1200,
            "count": 3,
            "id": "SQUASH",
        },
        {
            "copper": 1400,
            "count": 6,
            "id": "SQUASH",
        },
        {
            "copper": 1600,
            "count": 12,
            "id": "SQUASH",
        },
        {
            "copper": 1800,
            "count": 24,
            "id": "SQUASH",
        },
        {
            "copper": 2000,
            "count": 48,
            "id": "SQUASH",
        },
        {
            "copper": 2250,
            "count": 96,
            "id": "SQUASH",
        },
        {
            "copper": 2500,
            "count": 3,
            "id": "FERMENTO",
        },
        {
            "copper": 2750,
            "count": 6,
            "id": "FERMENTO",
        },
        {
            "copper": 3000,
            "count": 12,
            "id": "FERMENTO",
        },
        {
            "copper": 3300,
            "count": 2,
            "id": "CONDENSED_FERMENTO",
        },
        {
            "copper": 3600,
            "count": 4,
            "id": "CONDENSED_FERMENTO",
        },
        {
            "copper": 4000,
            "count": 8,
            "id": "CONDENSED_FERMENTO",
        },
    ],
    "speed": [
        {
            "count": 128,
            "id": "ENCHANTED_WHEAT"
        },
        {
            "count": 2,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 256,
            "id": "ENCHANTED_WHEAT"
        },
        {
            "count": 4,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 512,
            "id": "ENCHANTED_WHEAT"
        },
        {
            "count": 8,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 8,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 16,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 12,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 32,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 16,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 40,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 24,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 48,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 32,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 64,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 40,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 96,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 48,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 128,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 64,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 192,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 96,
            "id": "ENCHANTED_HAY_BALE"
        },
        {
            "count": 256,
            "id": "ENCHANTED_GOLDEN_CARROT"
        },
        {
            "count": 128,
            "id": "ENCHANTED_HAY_BALE"
        },
    ],
    "multi_drop": [
        {
            "count": 1,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 64,
            "id": "ENCHANTED_PUMPKIN"
        },
        {
            "count": 2,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 1,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 4,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 2,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 8,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 4,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 16,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 8,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 32,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 16,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 48,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 24,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 64,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 32,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 80,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 48,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 112,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 64,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 144,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 96,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 176,
            "id": "ENCHANTED_BAKED_POTATO"
        },
        {
            "count": 128,
            "id": "POLISHED_PUMPKIN"
        },
        {
            "count": 224,
            "id": "ENCHANTED_BAKED_POTATO"
        },
    ],
    "fuel_cap": [
        {
            "count": 1,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 4,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 2,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 8,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 4,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 16,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 8,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 32,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 16,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 40,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 32,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 48,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 40,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 64,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 48,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 96,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 64,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 128,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 96,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 192,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 144,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 288,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 192,
            "id": "ENCHANTED_SUGAR_CANE"
        },
        {
            "count": 384,
            "id": "ENCHANTED_MELON_BLOCK"
        },
        {
            "count": 256,
            "id": "ENCHANTED_SUGAR_CANE"
        },
    ],
    "organic_matter_cap": [
        {
            "count": 1,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 3,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 2,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 6,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 4,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 12,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 7,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 24,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 10,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 48,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 16,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 64,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 24,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 96,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 32,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 128,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 40,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 160,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 48,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 208,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 64,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 256,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 96,
            "id": "ENCHANTED_CACTUS"
        },
        {
            "count": 320,
            "id": "ENCHANTED_COOKIE"
        },
        {
            "count": 128,
            "id": "ENCHANTED_CACTUS"
        },
    ],
    "cost_reduction": [
        {
            "count": 32,
            "id": "ENCHANTED_BROWN_MUSHROOM"
        },
        {
            "count": 1,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 2,
            "id": "ENCHANTED_HUGE_MUSHROOM_2"
        },
        {
            "count": 2,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 4,
            "id": "ENCHANTED_HUGE_MUSHROOM_1"
        },
        {
            "count": 4,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 8,
            "id": "ENCHANTED_HUGE_MUSHROOM_2"
        },
        {
            "count": 8,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 16,
            "id": "ENCHANTED_HUGE_MUSHROOM_1"
        },
        {
            "count": 16,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 24,
            "id": "ENCHANTED_HUGE_MUSHROOM_2"
        },
        {
            "count": 32,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 32,
            "id": "ENCHANTED_HUGE_MUSHROOM_1"
        },
        {
            "count": 48,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 48,
            "id": "ENCHANTED_HUGE_MUSHROOM_2"
        },
        {
            "count": 64,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 64,
            "id": "ENCHANTED_HUGE_MUSHROOM_1"
        },
        {
            "count": 80,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 96,
            "id": "ENCHANTED_HUGE_MUSHROOM_2"
        },
        {
            "count": 112,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 128,
            "id": "ENCHANTED_HUGE_MUSHROOM_1"
        },
        {
            "count": 160,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 160,
            "id": "ENCHANTED_HUGE_MUSHROOM_2"
        },
        {
            "count": 224,
            "id": "MUTANT_NETHER_STALK"
        },
        {
            "count": 192,
            "id": "ENCHANTED_HUGE_MUSHROOM_1"
        },
    ],
    "speed_attribute": [
        {
            "count": 1,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 2,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 3,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 4,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 5,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 6,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 7,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 8,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 12,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
        {
            "count": 16,
            "id": "SHARD_BAYOU_SLUDGE",
            "rarity": "uncommon",
        },
    ]
}