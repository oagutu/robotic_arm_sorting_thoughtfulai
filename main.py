from typing import Literal


PackageStack = Literal['STANDARD', 'SPECIAL', 'REJECTED']
# - STANDARD: standard packages (those that are not bulky or heavy) can be handled normally.
# - SPECIAL: packages that are either heavy or bulky can't be handled automatically.
# - REJECTED: packages that are **both** heavy and bulky are rejected.

# threshold values
BULKY_VOLUME: float = 1_000_000
BULKY_DIMENSION: float = 150
HEAVY_MASS: float = 20

def sort(width: float, height: float, length: float, mass: float) -> PackageStack:
    package_stack: PackageStack = 'STANDARD'
    volume: float = width * height * length

    if (
        any([val <= 0 for val in [width, height, length, mass]])
        or (volume > BULKY_VOLUME and mass > HEAVY_MASS)
    ):
        package_stack = 'REJECTED'
    elif (
        any([val >= BULKY_DIMENSION for val in [width, height, length, mass]])
        or volume >= BULKY_VOLUME or mass >= HEAVY_MASS
    ):
        package_stack = 'SPECIAL'
    
    return package_stack
