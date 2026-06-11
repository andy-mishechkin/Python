#!/usr/bin/env python3

import mcpi.minecraft as minecraft
import mcpi.block as block

craft = minecraft.Minecraft.create()

def Building(Start_Building_x, 
             Start_Building_y,
             Start_Building_z,
             AmountOfFloors
             ):
    
    # Размеры этажа
    FLOOR_LENGTH = 10 
    FLOOR_WIDTH = 10
    FLOOR_HEIGHT = 4

    End_Building_x = Start_Building_x+FLOOR_LENGTH+2
    End_Building_y = Start_Building_y-1
    End_Building_z = Start_Building_z+FLOOR_WIDTH+2

    print("Building the foundation")
    print("Start X of the foundation: " + str(Start_Building_x))
    print("Start Y of the foundation: " + str(Start_Building_y))
    print("Start Z of the foundation: " + str(Start_Building_z))

    print("End X of the foundation: " + str(End_Building_x))
    print("End Y of the foundation: " + str(End_Building_y))
    print("End Z of the foundation: " + str(End_Building_z))
    print("---------------------------------------------")

    # Закладка фундамента
    craft.setBlocks(Start_Building_x, Start_Building_y-1, Start_Building_z,
                    End_Building_x, End_Building_y, End_Building_z, block.BEDROCK.id)

    Start_Floor_x = Start_Building_x+1
    Start_Floor_y = Start_Building_y
    Start_Floor_z = Start_Building_z+1

    i = 1
    while i < (AmountOfFloors + 1):

        if (i != 1):
            Start_Floor_y = Start_Building_y + (FLOOR_HEIGHT * (i-1)) + (i-1)
        
        End_Floor_x = Start_Floor_x + FLOOR_LENGTH
        End_Floor_y = Start_Floor_y + FLOOR_HEIGHT
        End_Floor_z = Start_Floor_z + FLOOR_WIDTH

        print("Building the floor " + str(i))
        print("Start X of the "+ str(i) + " floor: " + str(Start_Floor_x))
        print("Start Y of the "+ str(i) + " floor: " + str(Start_Floor_y))
        print("Start Z of the "+ str(i) + " floor: " + str(Start_Floor_z))

        print("End X of the "+ str(i) + " floor: " + str(End_Floor_x))
        print("End Y of the "+ str(i) + " floor: " + str(End_Floor_y))
        print("End Z of the "+ str(i) + " floor: " + str(End_Floor_z))
        print("---------------------------------------------")

        # Возведение стен
        craft.setBlocks(Start_Floor_x, Start_Floor_y, Start_Floor_z,
                        End_Floor_x, End_Floor_y, End_Floor_z, block.COBBLESTONE.id)
        craft.setBlocks(Start_Floor_x+1, Start_Floor_y, Start_Floor_z+1,
                        End_Floor_x-1, End_Floor_y, End_Floor_z-1, block.AIR.id)
        
        midx = Start_Floor_x + FLOOR_LENGTH/2
        if (i == 1):
            # Создание двери
            craft.setBlocks(midx, Start_Floor_y, Start_Floor_z,
                            midx, Start_Floor_y+1, Start_Floor_z, block.AIR.id)
            craft.setBlock(midx, Start_Floor_y, Start_Floor_z, 64, 0)
            #craft.setBlock(midx, Start_Floor_y+1, Start_Floor_z, 64, 0)

        # Создание окон
        craft.setBlocks(midx-3, Start_Floor_y+1, Start_Floor_z,
                       midx-2, Start_Floor_y+2, Start_Floor_z, block.GLASS.id)
        craft.setBlocks(midx+3, Start_Floor_y+1, Start_Floor_z,
                       midx+4, Start_Floor_y+2, Start_Floor_z, block.GLASS.id)
        craft.setBlocks(midx-3, Start_Floor_y+1, Start_Floor_z+FLOOR_WIDTH,
                       midx-2, Start_Floor_y+2, Start_Floor_z+FLOOR_WIDTH, block.GLASS.id)
        craft.setBlocks(midx+3, Start_Floor_y+1, Start_Floor_z+FLOOR_WIDTH,
                       midx+4, Start_Floor_y+2, Start_Floor_z+FLOOR_WIDTH, block.GLASS.id)

        # Создание перекрытия
        craft.setBlocks(Start_Floor_x, End_Floor_y, Start_Floor_z,
                        End_Floor_x, End_Floor_y, End_Floor_z, block.WOOD.id)
        # Создание проема в перекрытии и лестницы
        if (i != AmountOfFloors):
            craft.setBlocks(midx-1, End_Floor_y, End_Floor_z-1,
                            midx, End_Floor_y, End_Floor_z-2, block.AIR.id)
            craft.setBlocks(midx-1, Start_Floor_y, End_Floor_z-1,
                            midx, End_Floor_y, End_Floor_z-1, block.LADDER.id)
        
        i = i+1
    print("Building complete")

CurrentPos = craft.player.getTilePos()

print("Current position X: " + str(CurrentPos.x))
print("Current position Y: " + str(CurrentPos.y))
print("Current position Z: " + str(CurrentPos.z))
print("---------------------------------------------")


ShouldClearSpace = input("Should clear the space ? Press 'Y' for clearing or any other key for skipping: ")
if ShouldClearSpace.lower() == 'y':
    CLEAR_SPACE_LENGTH = 100
    CLEAR_SPACE_WIDTH = 20
    CLEAR_SPACE_HEIGHT = 30

    #Очистка площади
    craft.setBlocks(CurrentPos.x, CurrentPos.y, CurrentPos.z-CLEAR_SPACE_WIDTH, 
                    CurrentPos.x+CLEAR_SPACE_LENGTH, CurrentPos.y+CLEAR_SPACE_HEIGHT, CurrentPos.z+CLEAR_SPACE_WIDTH, block.AIR.id)

Building_x = CurrentPos.x + 2
Building_y = CurrentPos.y
Building_z = CurrentPos.z

# Цикл постройки домов
for i in range(1,6):
    Building(Building_x, Building_y, Building_z, i)
    Building_x = Building_x + 20

# Постройка дороги
craft.setBlocks(CurrentPos.x , CurrentPos.y-1, CurrentPos.z-1,
                CurrentPos.x+100, CurrentPos.y-1, CurrentPos.z-4, block.STONE_BRICK.id)
