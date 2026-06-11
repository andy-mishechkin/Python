#!/usr/bin/env python3
import mcpi.minecraft as minecraft
import mcpi.block as block

craft = minecraft.Minecraft.create()
CurrentPos = craft.player.getTilePos()

CubeSideSize = int(input("Cube size: "))


#Cleare square
craft.postToChat("Clear square with the size " + str(CubeSideSize*2))
craft.setBlocks(CurrentPos.x, CurrentPos.y, CurrentPos.z, 
                CurrentPos.x+CubeSideSize, CurrentPos.y+CubeSideSize, CurrentPos.z+CubeSideSize, block.AIR.id)
craft.setBlocks(CurrentPos.x, CurrentPos.y, CurrentPos.z, 
                CurrentPos.x-CubeSideSize, CurrentPos.y+CubeSideSize, CurrentPos.z-CubeSideSize, block.AIR.id)