def TowerBuilder(nFloors):
    Floors = list()
    for i in range(nFloors):
        arr_bricks = [' '] * (nFloors + (nFloors -1))
        center_point = len(arr_bricks) // 2
        pos = center_point
        while(pos >= center_point - i):
            arr_bricks[pos] = '*'
            pos -= 1
        pos = center_point
        while(pos <= center_point + i):
            arr_bricks[pos] = '*'
            pos += 1
        Floors.append(arr_bricks)
    for i in range(len(Floors)):
        print(''.join(Floors[i]))

nFloors = input("Input amount of floors: ")
TowerBuilder(int(nFloors))
