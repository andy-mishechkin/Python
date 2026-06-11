#!/usr/bin/env python3
import mcpi.minecraft as minecraft
craft = minecraft.Minecraft.create()
craft.postToChat("This is cord1.py script")

while True:
    cor = craft.player.getTilePos()
    print("The current Warden position: " + str(cor.x), str(cor.y), str(cor.z))
    craft.postToChat("x = " + str(cor.x) + " y = " + str(cor.y) + " z = " + str(cor.z))
