
import pygame as pyg

from enum import IntEnum, IntFlag

class DisplayFlags(IntFlag):
    Fullscreen = pyg.FULLSCREEN
    DoubleBuffer = pyg.DOUBLEBUF
    HardwareSurface = pyg.HWSURFACE
    OpenGL = pyg.OPENGL
    Resizable = pyg.RESIZABLE
    NoFrame = pyg.NOFRAME
    Scaled = pyg.SCALED
    Shown = pyg.SHOWN
    Hidden = pyg.HIDDEN