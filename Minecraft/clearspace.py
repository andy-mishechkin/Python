#!/usr/bin/env python3
import mcpi.minecraft as minecraft
import mcpi.block as block

craft = minecraft.Minecraft.create()
CurrentPos = craft.player.getTilePos()

CLEAR_SPACE_LENGTH = 100
CLEAR_SPACE_WIDTH = 50
CLEAR_SPACE_HEIGHT = 30

#Очистка площади
craft.setBlocks(CurrentPos.x, CurrentPos.y, CurrentPos.z+CLEAR_SPACE_WIDTH, 
                CurrentPos.x+CLEAR_SPACE_LENGTH, CurrentPos.y+CLEAR_SPACE_HEIGHT, CurrentPos.z-CLEAR_SPACE_WIDTH, block.AIR.id)
