#!/usr/bin/env python3
import mcpi.minecraft as minecraft
import mcpi.block as block

craft = minecraft.Minecraft.create()

#Current player position
CurrentPos = craft.player.getTilePos()

#Set Block
craft.setBlock(CurrentPos.x+2, CurrentPos.y, CurrentPos.z, block.BEDROCK.id)
craft.setBlock(CurrentPos.x+2, CurrentPos.y, CurrentPos.z+2, block.ICE.id)
craft.setBlock(CurrentPos.x+2, CurrentPos.y+2, CurrentPos.z+2, block.DIAMOND_BLOCK.id)

craft.setBlocks(CurrentPos.x+4, CurrentPos.y+4, CurrentPos.z+4, CurrentPos.x+14, CurrentPos.y+14, CurrentPos.z+14, block.DIAMOND_BLOCK.id)
craft.setBlocks(CurrentPos.x+4, CurrentPos.y+4, CurrentPos.z+4, CurrentPos.x+14, block.DIAMOND_BLOCK.id)
