import unittest

import pygame
from pygame import enums

class DisplayFlagsTest(unittest.TestCase):
    def test_enums_equal_constants(self):
        for enumName, enum in enums.DisplayFlags._member_map_.items():
            with self.subTest(enumName):
                self.assertEqual(
                    enum.value,
                    getattr(pygame, enumName)
                )
    
class GLAttributeTest(unittest.TestCase):
    def test_enums_equal_constants(self):
        for enumName, enum in enums.GLAttribute._member_map_.items():
            name = f"GL_{enumName}"
            with self.subTest(name):
                self.assertEqual(
                    enum.value,
                    getattr(pygame, name)
                )