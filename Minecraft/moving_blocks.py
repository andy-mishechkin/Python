#!/usr/bin/env python3
import mcpi.minecraft as minecraft
import mcpi.block as block
import time

craft = minecraft.Minecraft.create()
CurrentPos = craft.player.getTilePos()

def Linear_Motion(Start_x, Start_y, Start_z, length, BlockId):
    for i in range(length):
        craft.setBlock(Start_x+i, Start_y, Start_z,0)
        craft.setBlock(Start_x+1+i, Start_y, Start_z, BlockId)
        time.sleep(0.1)

def Jumping_Motion(Start_x, Start_y, Start_z, length, height, BlockId):
    End_x = Start_x + length 

    Block_x = Start_x
    Block_y = Start_y
    StartPos_x = Start_x
    StartPos_y = Start_y
    
    while Block_x <= End_x:
        for i in range(height):
            if (Block_x > End_x):
                Down_Block(Block_x, Block_y, Start_z, Start_y, BlockId)
                return
            
            PrevBlock_x = StartPos_x+i
            Block_x = StartPos_x+1+i
            
            PrevBlock_y = StartPos_y+i
            Block_y = StartPos_y+1+i

            craft.setBlock(PrevBlock_x, PrevBlock_y, Start_z, 0)
            craft.setBlock(Block_x, Block_y, Start_z, BlockId)    
            time.sleep(0.1)

        Step_X = 0
        DOWN_START_X = Block_x
        DOWN_START_Y = Block_y
        for i in range (DOWN_START_Y, Start_y, -1):
            if (Block_x > End_x):
                Down_Block(Block_x, Block_y, Start_z, Start_y, BlockId)
                return
            PrevBlock_x = DOWN_START_X + Step_X
            Block_x = DOWN_START_X+1+Step_X
            
            PrevBlock_y = i
            Block_y = i-1

            craft.setBlock(PrevBlock_x, PrevBlock_y, Start_z, 0)
            craft.setBlock(Block_x, Block_y, Start_z, BlockId)
            Step_X = Step_X+1
            time.sleep(0.1)
        StartPos_x = Block_x
        StartPos_y = Block_y

def Down_Block(Block_x, Block_y, Block_z, Start_y, BlockId):
    if (Block_y > Start_y):
        for i in range (Block_y, Start_y, -1):
            craft.setBlock(Block_x, i, Block_z, 0)
            craft.setBlock(Block_x, i-1, Block_z, BlockId)
            time.sleep(0.1)

def ToMoveLineary(StartPos_x, StartPos_y, StartPos_z, Length, AmountOfBlocks, BlockId):
    Pos_z = StartPos_z
    i=1
    while i < (AmountOfBlocks + 1):
        Linear_Motion(StartPos_x, StartPos_y, Pos_z, Length, BlockId)
        Pos_z = Pos_z - 1
        i = i+1
        time.sleep(0.1)

def ToMoveJumping(StartPos_x, StartPos_y, StartPos_z, AmountOfBlocks, Length, BlockId):
    Pos_z = StartPos_z
    i=1
    while i < (AmountOfBlocks + 1):
        Jumping_Motion(StartPos_x, StartPos_y, Pos_z, Length, i, BlockId)
        Pos_z = Pos_z - 1
        i = i+1
        time.sleep(0.1) 

craft.postToChat("Jumping the diamond blocks!")
ToMoveJumping(CurrentPos.x, CurrentPos.y, CurrentPos.z, 7, 50, block.DIAMOND_BLOCK.id)

ToExploide = input("Will we to blow it up something (press Y or any key to discard): ")
if ToExploide.lower() != 'y':
    exit(0)

# Взрывные работы
print("Explosion preparing.")
CurrentPos = craft.player.getTilePos()
RowAmountOfTNTs = input("Input the amount of TNT blocks in row: ")
ColumnAmountOfTnt = input("Input the amount of TNT blocks in column: ")
distance = input("Set the distance: ")
for i in range (CurrentPos.y, CurrentPos.y+int(ColumnAmountOfTnt)):
    ToMoveLineary(CurrentPos.x, i, CurrentPos.z, int(distance), int(RowAmountOfTNTs), block.TNT.id)
craft.postToChat("[!] WARNING. Throw the fire ")
time.sleep(3)
ToMoveLineary(CurrentPos.x, CurrentPos.y+int(ColumnAmountOfTnt), CurrentPos.z, int(distance), 1, block.FIRE.id)