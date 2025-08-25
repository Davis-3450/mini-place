from enum import Enum

import numpy as np
from pydantic import BaseModel


class RGB(BaseModel):
    red: int
    green: int
    blue: int


class Colors(Enum):
    RED = RGB(red=255, green=0, blue=0)
    GREEN = RGB(red=0, green=255, blue=0)
    BLUE = RGB(red=0, green=0, blue=255)
    YELLOW = RGB(red=255, green=255, blue=0)
    CYAN = RGB(red=0, green=255, blue=255)
    MAGENTA = RGB(red=255, green=0, blue=255)


class Pixel(BaseModel):
    x: int
    y: int
    color: np.ndarray
