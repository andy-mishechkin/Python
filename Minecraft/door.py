#!/usr/bin/env python3
import mcpi.minecraft as minecraft
craft = minecraft.Minecraft.create()

while True:
    cor = craft.player.getTilePos()
    if cor.x == 46 and cor.y == 69 and cor.z == -884:
        craft.postToChat("Open the door")
    else:
        craft.postToChat("Go to the door")



