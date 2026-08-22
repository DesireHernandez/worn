from enum import Enum


class ClothingCategory(str, Enum):
    TOPS = "Tops"
    BOTTOMS = "Bottoms"
    DRESSES = "Dresses"
    OUTERWEAR = "Outerwear"
    SHOES = "Shoes"
    ACCESSORIES = "Accessories"
    ACTIVEWEAR = "Activewear"
    SLEEPWEAR = "Sleepwear"
    HEADWEAR = "Headwear"
    BELTS = "Belts"
    SCARVES = "Scarves"
    GLASSES = "Glasses"


class OwnershipStatus(str, Enum):
    OWNED = "Owned"
    NO_LONGER_OWNED = "No Longer Owned"
