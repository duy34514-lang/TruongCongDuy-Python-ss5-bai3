while True:
    classs = int(input('số lượng phòng học là'))
    if classs < 0:
        print('vui lòng nhập đúng')
        continue
    for i in range(classs):
        while True:
            row = int(input(f'số lượng hàng ghế của phòng {i+1} là'))
            chair = int(input(f'số lượng ghế trên 1 hàng của phòng {i+1} là'))
            if row < 0 or chair < 0 or row > 10 or chair > 10:
                print('vui lòng nhập đúng')
                continue
            break
        for r in range(row):
            for c in range(chair):
                print('*', end='')
            print('')

    while True:
        choice = input('bạn con muốn kiểm tra lớp không y/n ')
        if choice in ['y', 'n']:
            break

    if choice == 'y':
        continue
    break
