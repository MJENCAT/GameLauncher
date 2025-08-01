# M.J.E.N

import pygame, csv, random, time, subprocess, os, shutil
from pathlib import Path
from tkinter import filedialog

WIDTH, HEIGHT = 800, 500

pygame.display.set_caption("Game Launcher")
win = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

pygame.font.init() # Font
fontl = "arial bold" # Menu
font = pygame.font.SysFont(fontl, 50)
fontL = pygame.font.SysFont(fontl, 35)
main_path = f"{Path(os.path.abspath(__file__)).parent}\\GLFILES\\"
if not Path(main_path).exists():
    import zipfile
    mjen = Path(main_path)
    mjen.mkdir()
    with zipfile.ZipFile(Path(f"{mjen.parent}"+"\\GLFILES.mxe")) as zip:
        zip.extractall(main_path)
    shutil.copy(f"{mjen.parent}"+"\\GLFILES.mxe", main_path)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

if True: # valuables
    # M.J.E.N Menu
    mjen = [False, "info", False] # 1. run | 2. nothing | 3. dirty bg
    if mjen[2]:
        dirty = pygame.transform.scale(pygame.image.load(f"{main_path}dirty.png"), (WIDTH, HEIGHT))
    switch = False
    nw = 10
    tf = False # DLT?
    switch_on = pygame.transform.scale(pygame.image.load(f"{main_path}switch-on-100.png"), (60, 60))
    switch_off = pygame.transform.scale(pygame.image.load(f"{main_path}switch-off-100.png"), (60, 60))
    name = random.choice([1, 2, 3, 4])
    match name:
        case 1: name = f"{main_path}one.png"
        case 2: name = f"{main_path}two.png"
        case 3: name = f"{main_path}three.png"
        case 4: name = f"{main_path}four.png"
    me_bg_box = pygame.transform.scale(pygame.image.load(name), (WIDTH-nw, HEIGHT-nw))
    home = pygame.transform.scale(pygame.image.load(f"{main_path}home-512.png"), (50, 50))
    super_mario_icon = pygame.transform.scale(pygame.image.load(f"{main_path}SPRMRO.png"), (50, 50))


    selected_color = (200, 100, 0) # Fsettings, Manual_Settings, details_right, change_icon_tf
    selected_color_yesno = (255, 255, 0) # Manual_Settings
    rgb = (0, 0, 0) # Floading, after_Floading, Fsettings, Automaic_Settings, Manual_Settings
    main_color = (25, 185, 255)
    bg_color = 150
    background_color = main_color # ALL
    icolor = 0 # Floading, after_Floading, Automaic_Settings
    whycolor = 0
    new = main_color

    name = ["New User", 175]

    check_tf = True # Floading, Fsettings, details_left
    Floading = True
    after_Floading = False
    run = True
    count = 0 # Floading, after_Floading, details_right
    manual_col = 0
    Automaic_Settings = False
    Manual_Settings =  False
    Fsettings = False
    main = False
    rename_name = False
    change_name = False
    right_manu_set = 15
    add_value = 1.09
    List = []
    games = []
    game_info = []
    ran = []
    for i in range(256):
        ran.append(i)

    # INPUT -> add game
    input_box = pygame.Rect(100, 110, 300, 48)
    color_inactive = pygame.Color('black')
    color_active = pygame.Color('white')
    color = color_inactive
    active = False
    text = ''
    add = False
    ex_file = 1 # 1 -> question | 2 -> check | 3 -> Xno | control 4 -> details_right
    info_text = ""
    add_game = pygame.transform.scale(pygame.image.load(f"{main_path}add-64.png"), (128, 128))
    file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (128, 128))
    question = pygame.transform.scale(pygame.image.load(f"{main_path}question-mark-100.png"), (64, 64))
    check = pygame.transform.scale(pygame.image.load(f"{main_path}check-mark-100.png"), (64, 64))
    Xno = pygame.transform.scale(pygame.image.load(f"{main_path}multiplication-100.png"), (64, 64))
    trash = pygame.transform.scale(pygame.image.load(f"{main_path}trash-512.png"), (128, 128))

    # RIGHT MENU (main = True)
    isettings = pygame.transform.scale(pygame.image.load(f"{main_path}gear-80.png"), (64, 64))
    # itrash = pygame.transform.scale(pygame.image.load(f"{main_path}remove-100.png"), (64, 64))
    iadd = pygame.transform.scale(pygame.image.load(f"{main_path}add-100.png"), (64, 64))
    idetails = pygame.transform.scale(pygame.image.load(f"{main_path}details-400.png"), (64, 64))
    irefresh = pygame.transform.scale(pygame.image.load(f"{main_path}refresh-500.png"), (64, 64))
    icmd = pygame.transform.scale(pygame.image.load(f"{main_path}cmd-96.png"), (55, 55))
    itime = pygame.transform.scale(pygame.image.load(f"{main_path}timer-64.png"), (40, 40))
    iname = pygame.transform.scale(pygame.image.load(f"{main_path}account-100.png"), (45, 45))
    iexit = pygame.transform.scale(pygame.image.load(f"{main_path}logout-100.png"), (64, 64))

    # MAIN MENU
    check_color = True
    run_time = False
    details_left = False
    details_right = False
    elapsed_time = 0
    num_games = 0
    hour = 0
    minutes = 0
    seconds = 0
    code = ""
    icon_set = 81
    loc = [[5, 65], [285, 450]]
    time_string = "Timer:00:00:00"
    start_time = time.time()

    # CMD
    cmd = False
    Mcmd = pygame.transform.scale(pygame.image.load(f"{main_path}cmd-64.png"), (150, 150))
    Rcmd = pygame.transform.scale(pygame.image.load(f"{main_path}check-100.png"), (150, 150))
    Tcmd = pygame.transform.scale(pygame.image.load(f"{main_path}remove-100.png"), (150, 150))
    CHcmd = pygame.transform.scale(pygame.image.load(f"{main_path}checked-checkbox-100.png"), (64, 64))

    # DETAILS RIGHT
    change_icon = pygame.transform.scale(pygame.image.load(f"{main_path}change-100.png"), (64, 64))
    rename = pygame.transform.scale(pygame.image.load(f"{main_path}rename-100.png"), (64, 64))
    open_file_location = pygame.transform.scale(pygame.image.load(f"{main_path}folder-location.png"), (64, 64))

    # CHANGE ICON
    change_icon_tf = False
    your_picture = [pygame.transform.scale(pygame.image.load(f"{main_path}python-100.png"), (128, 128)), pygame.transform.scale(pygame.image.load(f"{main_path}python-100.png"), (128, 128))]
    submit = pygame.transform.scale(pygame.image.load(f"{main_path}check-64.png"), (128, 128))
    TrueFalse = [False, False]

def Super_Mario():
    # M.J.E.N
    root_path = main_path+"\\SuperMario\\"
    def create_files():
        if not Path(root_path).exists():
            Path(root_path).mkdir()
        import zipfile
        if Path(main_path+"SM.mxe\\").exists():
            with zipfile.ZipFile(Path(main_path+"SM.mxe\\")) as zip:
                zip.extractall(root_path)
        elif Path(main_path+"GLFILES.mxe\\").exists():
            with zipfile.ZipFile(Path(main_path+"GLFILES.mxe\\")) as zip:
                zip.extractall(main_path)
            with zipfile.ZipFile(Path(main_path+"SM.mxe\\")) as zip:
                zip.extractall(root_path)
        elif Path(f"{Path(main_path).parent}"+"\\GLFILES.mxe\\").exists():
            with zipfile.ZipFile(Path(f"{Path(main_path).parent}"+"\\GLFILES.mxe\\")) as zip:
                zip.extractall(main_path)
            with zipfile.ZipFile(Path(main_path+"SM.mxe\\")) as zip:
                zip.extractall(root_path)
            shutil.copy(f"{Path(main_path).parent}"+"\\GLFILES.mxe", main_path)
        else:
            print("< ERROR: where is GLFILES.mxe? >")
            raise "< ERROR: where is GLFILES.mxe? >"

    try:
        create_files()
        print("\nStart Game\n")
        global tf
        pygame.font.init() # Font
        fontg = "arial bold" # Game
        fontl = "arial bold" # Menu
        endoftheline = False

        pygame.display.set_caption("Super Mario BHM")

        mario01 = pygame.image.load(f"{root_path}Mario\\m01.png")
        mario02 = pygame.image.load(f"{root_path}Mario\\m02.png")
        mario04 = pygame.image.load(f"{root_path}Mario\\m04.png")
        mario05 = pygame.image.load(f"{root_path}Mario\\m05.png")
        mario06 = pygame.image.load(f"{root_path}Mario\\m06.png")
        mario07 = pygame.image.load(f"{root_path}Mario\\m07.png")
        mario08 = pygame.image.load(f"{root_path}Mario\\m08.png")
        mario09 = pygame.image.load(f"{root_path}Mario\\m09.png")

        ground_image = pygame.image.load(f"{root_path}common objects\\sngbr.png")
        ll1_image = pygame.image.load(f"{root_path}common objects\\ll1.png")
        cstlk_image = pygame.image.load(f"{root_path}common objects\\cstlk.png")
        mleprchm_image = pygame.image.load(f"{root_path}common objects\\mleprchm.png")
        svl1_image = pygame.image.load(f"{root_path}common objects\\svl1.png")
        svl2_image = pygame.image.load(f"{root_path}common objects\\svl2.png")
        svl3_image = pygame.image.load(f"{root_path}common objects\\svl3.png")
        hnbl_image = pygame.image.load(f"{root_path}common objects\\hnbl.png")

        br2_image = pygame.image.load(f"{root_path}outside scenery\\br2.png")
        bt_image = pygame.image.load(f"{root_path}outside scenery\\bt.png")
        tpb_image = pygame.image.load(f"{root_path}outside scenery\\tpb.png")
        tpk_image = pygame.image.load(f"{root_path}outside scenery\\tpk.png")
        chz_image = pygame.image.load(f"{root_path}outside scenery\\chz.png")
        drkhtsab_image = pygame.image.load(f"{root_path}outside scenery\\drkhtsab.png")
        drkhtsak_image = pygame.image.load(f"{root_path}outside scenery\\drkhtsak.png")
        ab1_image = pygame.image.load(f"{root_path}outside scenery\\ab1.png")
        brtk_image = pygame.image.load(f"{root_path}outside scenery\\brtk.png")

        mvdmzb_image = pygame.image.load(f"{root_path}Bowser\\mvdmzb.png")
        bw1_image = pygame.image.load(f"{root_path}Bowser\\bw1.png")
        bwt1_image = pygame.image.load(f"{root_path}Bowser\\bwt1.png")
        tbr2_image = pygame.image.load(f"{root_path}Bowser\\tbr2.png")

        sp120_image = pygame.image.load(f"{root_path}star power\\sp120.png")
        sp113_image = pygame.image.load(f"{root_path}star power\\sp113.png")

        prg0_image = pygame.image.load(f"{root_path}e-piranahs\\prg0.png")
        prg1_image = pygame.image.load(f"{root_path}e-piranahs\\prg1.png")

        def ground():
            new_x = 0
            while True:
                win.blit(ground_image, (new_x, 465))
                new_x+=33
                if new_x > WIDTH:
                    break

        def load(texture, x, y):
                win.blit(texture, (x, y))

        def menu():
            def load_menu():
                win.fill(background_color)
                win.blit(tpb_image, (600, 360))
                win.blit(brtk_image, (500, HEIGHT-340))
                win.blit(brtk_image, (530, HEIGHT-370))
                win.blit(brtk_image, (560, HEIGHT-400))
                win.blit(brtk_image, (590, HEIGHT-430))
                win.blit(brtk_image, (620, HEIGHT-430))
                win.blit(ab1_image, (0, HEIGHT-80))
                win.blit(ab1_image, (115, HEIGHT-80))
                win.blit(ab1_image, (230, HEIGHT-80))
                win.blit(ab1_image, (345, HEIGHT-80))
                win.blit(ab1_image, (460, HEIGHT-80))
                win.blit(ab1_image, (575, HEIGHT-80))
                win.blit(ab1_image, (690, HEIGHT-80))
                win.blit(br2_image, (300, 150))

            background_color = random.choice([BLACK, (255, 130, 0), (255, 130, 255), (70, 160, 255), (0, 160, 0), (100, 0, 0), (100, 0, 255)])
            
            selection = 1
            set_x = 50 # loc Chiz
            set_y = -60 # loc Chiz
            load_menu()
            
            win.blit(font.render("continue with Enter", True, WHITE), (230, HEIGHT/2-250))
            win.blit(font.render("World 1", True, GREEN), (set_x, HEIGHT/2+set_y))
            win.blit(font.render("...", True, WHITE), (set_x, HEIGHT/2+40+set_y))
            win.blit(font.render("Help", True, WHITE), (set_x, HEIGHT/2+100+set_y))
            win.blit(font.render("E X I T", True, WHITE), (set_x, HEIGHT/2+160+set_y))

            while True:
                try:
                    clock.tick(10)
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()

                    keys = pygame.key.get_pressed()

                    if keys[pygame.K_ESCAPE]:
                        pygame.quit()

                    if keys[pygame.K_RETURN]:
                        match selection:
                            case 1: return True
                            case 2: print("continue")
                            case 3: return False
                            case 4: return "exit"

                    if keys[pygame.K_DOWN]:
                        load_menu()
                        win.blit(font.render("continue with Enter", True, WHITE), (230, HEIGHT/2-250))
                        selection+=1
                        if selection == 5:
                            selection = 1
                        match selection:
                            case 1:
                                win.blit(font.render("World 1", True, GREEN), (set_x, HEIGHT/2+set_y))
                                win.blit(font.render("...", True, WHITE), (set_x, HEIGHT/2+40+set_y))
                                win.blit(font.render("Help", True, WHITE), (set_x, HEIGHT/2+100+set_y))
                                win.blit(font.render("E X I T", True, WHITE), (set_x, HEIGHT/2+160+set_y))
                            case 2:
                                win.blit(font.render("World 1", True, WHITE), (set_x, HEIGHT/2+set_y))
                                win.blit(font.render("...", True, GREEN), (set_x, HEIGHT/2+40+set_y))
                                win.blit(font.render("Help", True, WHITE), (set_x, HEIGHT/2+100+set_y))
                                win.blit(font.render("E X I T", True, WHITE), (set_x, HEIGHT/2+160+set_y))
                            case 3:
                                win.blit(font.render("World 1", True, WHITE), (set_x, HEIGHT/2+set_y))
                                win.blit(font.render("...", True, WHITE), (set_x, HEIGHT/2+40+set_y))
                                win.blit(font.render("Help", True, GREEN), (set_x, HEIGHT/2+100+set_y))
                                win.blit(font.render("E X I T", True, WHITE), (set_x, HEIGHT/2+160+set_y))
                            case 4:
                                win.blit(font.render("World 1", True, WHITE), (set_x, HEIGHT/2+set_y))
                                win.blit(font.render("...", True, WHITE), (set_x, HEIGHT/2+40+set_y))
                                win.blit(font.render("Help", True, WHITE), (set_x, HEIGHT/2+100+set_y))
                                win.blit(font.render("E X I T", True, RED), (set_x, HEIGHT/2+160+set_y))

                    if keys[pygame.K_UP]:
                        load_menu()
                        win.blit(font.render("continue with Enter", True, WHITE), (230, HEIGHT/2-250))
                        selection-=1
                        if selection == 0:
                            selection = 4
                        match selection:
                            case 1:
                                win.blit(font.render("World 1", True, GREEN), (set_x, HEIGHT/2+set_y))
                                win.blit(font.render("...", True, WHITE), (set_x, HEIGHT/2+40+set_y))
                                win.blit(font.render("Help", True, WHITE), (set_x, HEIGHT/2+100+set_y))
                                win.blit(font.render("E X I T", True, WHITE), (set_x, HEIGHT/2+160+set_y))
                            case 2:
                                win.blit(font.render("World 1", True, WHITE), (set_x, HEIGHT/2+set_y))
                                win.blit(font.render("...", True, GREEN), (set_x, HEIGHT/2+40+set_y))
                                win.blit(font.render("Help", True, WHITE), (set_x, HEIGHT/2+100+set_y))
                                win.blit(font.render("E X I T", True, WHITE), (set_x, HEIGHT/2+160+set_y))
                            case 3:
                                win.blit(font.render("World 1", True, WHITE), (set_x, HEIGHT/2+set_y))
                                win.blit(font.render("...", True, WHITE), (set_x, HEIGHT/2+40+set_y))
                                win.blit(font.render("Help", True, GREEN), (set_x, HEIGHT/2+100+set_y))
                                win.blit(font.render("E X I T", True, WHITE), (set_x, HEIGHT/2+160+set_y))
                            case 4:
                                win.blit(font.render("World 1", True, WHITE), (set_x, HEIGHT/2+set_y))
                                win.blit(font.render("...", True, WHITE), (set_x, HEIGHT/2+40+set_y))
                                win.blit(font.render("Help", True, WHITE), (set_x, HEIGHT/2+100+set_y))
                                win.blit(font.render("E X I T", True, RED), (set_x, HEIGHT/2+160+set_y))
                    
                    pygame.display.update()
                except BaseException as err:
                    print("Error: ", err)
                    break

        def help():
            background_color = random.choice([BLACK, (64, 64, 225), (70, 160, 255), (0, 160, 0), (100, 0, 0), (100, 0, 255)]) # random color
            try:
                def load_help():
                    forfor = 0
                    win.fill(background_color)
                    win.blit(font.render("W - Space : Jump", True, WHITE), (22, HEIGHT-450))
                    win.blit(font.render("A : Left", True, WHITE), (22, HEIGHT-400))
                    win.blit(font.render("S : Nothing", True, WHITE), (22, HEIGHT-350))
                    win.blit(font.render("D : Right", True, WHITE), (22, HEIGHT-300))

                    win.blit(font.render("E : Enter", True, WHITE), (400, HEIGHT-450))
                    win.blit(font.render("Up : Cheat = True", True, WHITE), (400, HEIGHT-400))
                    win.blit(font.render("Down : Cheat = False", True, WHITE), (400, HEIGHT-350))
                    win.blit(font.render("ESC : Exit", True, WHITE), (400, HEIGHT-300))

                    for i in range(30): # ceiling
                        win.blit(hnbl_image, (forfor, 0))
                        forfor+=30
                    forfor = 0
                    for i in range(7): # magma
                        win.blit(mvdmzb_image, (0+forfor, HEIGHT-80))
                        forfor+=115
                    win.blit(ll1_image, (560, HEIGHT-85))
                    forfor = 0
                    for i in range(5): # "?"
                        win.blit(svl1_image, (700+forfor, HEIGHT-150))
                        forfor+=30
                        
                    win.blit(svl2_image, (670, HEIGHT-150))
                    win.blit(svl3_image, (760, HEIGHT-150)) # -_-
                    win.blit(bw1_image, (700, HEIGHT-210))
                    win.blit(bwt1_image, (630, HEIGHT-210))
                    win.blit(sp120_image, (580, HEIGHT-170))
                    win.blit(tbr2_image, (590, HEIGHT-200))
                    win.blit(sp113_image, (200, HEIGHT-250))
                    
                    win.blit(font.render("-> exit with 'BackSpace' or 'ESC'", True, WHITE), (0, HEIGHT-200)) # 200 -> 150 ?
                    pygame.display.update()

                load_help()
                while True:
                    clock.tick(10)
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()

                    ky = pygame.key.get_pressed()
                    if ky[pygame.K_BACKSPACE] or ky[pygame.K_ESCAPE]: # ESCAPE -> Error
                        break
            except BaseException as err:
                print("Error: ", err)

        def world_1():

            def bg(): # BackGround Color
                win.fill((50, 185, 185))

            def move_left(chiz):
                bg()
                world(False)
                win.blit(chiz, (x, y))

            def move_bhm(chiz):
                bg()
                world(False)
                win.blit(chiz, (x, y))

            loc = [50, 500, 150, 200, 500, 250, 700, 1000, 1500, 2000]
            loc1 = [850, 1200, 1300]
            def world(move=True):
                
                if go:
                    move = False
                if move:
                    loc[0] = loc[0]-spd
                    loc[1] = loc[1]-spd
                    loc[2] = loc[2]-spd
                    loc[3] = loc[3]-spd
                    loc[4] = loc[4]-spd
                    loc[5] = loc[5]-spd
                    loc[6] = loc[6]-spd
                    loc[7] = loc[7]-spd
                    loc[8] = loc[8]-spd
                    loc1[0] = loc1[0]-spd
                    loc1[1] = loc1[1]-spd
                    loc1[2] = loc1[2]-spd
                bg()
                win.blit(font.render(f"Life: 3         World: 1-1       cheat: {cheat}       Time: {str(int(sec))}", True, WHITE), text_rect)
                load(chz_image, loc[0], 390)
                load(cstlk_image, loc[7], 300)
                load(mleprchm_image, loc[8], 110)
                ground()
                load(tpb_image, loc[1], 390)
                load(br2_image, loc[2], 85)
                load(br2_image, loc[3], 150)
                load(br2_image, loc[4], 50)
                load(bt_image, loc[5], 430)
                load(ll1_image, loc[6], 370)
                load(tpk_image, loc1[0], 425)
                load(drkhtsab_image, loc1[1], 370)
                load(drkhtsak_image, loc1[2], 400)
                match count:
                    case 1: win.blit(prg0_image, (prg, 320))
                    case 2: win.blit(prg1_image, (prg, 320))
                    case 3: win.blit(prg0_image, (prg, 320))

            go = False
            x = 0
            y = HEIGHT-70
            zamin = HEIGHT-70
            count = 1
            spd = 3
            here = 0
            prg = 715
            sec = 123
            cheat = False
            m, j, e, n = False, False, False, False #Cheat mjen
            text_rect = font.render("Start Text", True, WHITE).get_rect()
            text_rect.center = (130, 20)

            world()
            move_bhm(mario01)
            
            while True:                                                                             # World 1 -> loop
                clock.tick(240)
                sec-=0.01
                if int(sec) == 0:
                    print("time is up")
                    break
                world(False)
                move_bhm(mario01)
                
                for event in pygame.event.get():                                                    # Exit Chiz
                    if event.type == pygame.QUIT:
                        pygame.quit()

                keys = pygame.key.get_pressed()

                if keys[pygame.K_ESCAPE]:                                                           # Exit ESCAPE
                    print("E X I T")
                    pygame.quit()

                if keys[pygame.K_RETURN]:                                                           # Reset
                    loc = [50, 500, 150, 200, 500, 250, 700, 1000, 1500, 2000]
                    loc1 = [850, 1200, 1300]
                    prg = 715
                    here = 0
                    world()
                    x = 0
                    tf = True
                    go = False
                    move_bhm(mario01)
                
                if keys[pygame.K_SPACE] or keys[pygame.K_w]:                                        # Up -> jump
                    spd=1 # control

                    for i in range(150): # UP
                        if 675 < here < 760 and y > 340: # pipe
                            while not (y == zamin):
                                y+=1
                                world(False)
                                load(mario02, x, y)
                                pygame.display.update()
                            break
                        keys = pygame.key.get_pressed()
                        if keys[pygame.K_d] and not (675 <= here <= 760): # and not (675 < here < 760) -> f pipe
                            if x < 400:
                                here+=spd
                                x+=1
                            else:
                                here+=spd
                                prg-=spd
                                world()
                        if keys[pygame.K_a] and not (675 <= here <= 760): # and not (675 < here < 760) -> f pipe
                            if x < 0:
                                break
                            here-=spd
                            x-=1
                        y-=1
                        move_bhm(mario07)
                        pygame.display.update()

                    for i in range(150): # DOWN
                        if 35 < here < 160 and y == 360: # standing after jumping
                            break
                        if 675 < here < 760 and y == 340: # standing on pipe
                            break
                        if 675 < here < 760 and y > 340: # hitting -> pipe
                            while not (y == zamin):
                                y+=1
                                world(False)
                                load(mario02, x, y)
                                pygame.display.update()
                            break
                        keys = pygame.key.get_pressed()
                        if keys[pygame.K_d]:
                            if x < 400:
                                here+=spd
                                x+=1
                            else:
                                here+=spd
                                prg-=spd
                                world()
                        if keys[pygame.K_a]:    # <- b jump
                            if x < 0:
                                break
                            here-=spd
                            x-=1

                        y+=1
                        move_bhm(pygame.transform.flip(mario01, False, True))
                        pygame.display.update()
                    
                    move_bhm(mario01)
                    spd = 3 # control

                if here < 500:
                    if not (35 < here < 160): # standing after jumping
                        while not (y == zamin):
                            y+=1
                            world(False)
                            load(mario02, x, y)
                            pygame.display.update()
                else:
                    if not (675 < here < 760): # standing after jumping
                        while not (y == zamin):
                            y+=1
                            world(False)
                            load(mario02, x, y)
                            pygame.display.update()

                if keys[pygame.K_RIGHT] or keys[pygame.K_d]:                                        # Right
                    here+=spd #location
                    if 675 <= here <= 760 and y == zamin:
                        here = 675
                    else:
                        if x < 400:
                            world(False)
                            match count:
                                case 1: load(mario04, x, y); count = 2
                                case 2: load(mario05, x, y); count = 3
                                case 3: load(mario06, x, y); count = 1
                            x+=spd

                        if x == 400: # Move Dar Vasate Safhe
                            prg-=spd
                            tf = False
                            world()
                            match count:
                                case 1: load(mario04, 400, y); count = 2
                                case 2: load(mario05, 400, y); count = 3
                                case 3: load(mario06, 400, y); count = 1

                if keys[pygame.K_LEFT] or keys[pygame.K_a]:                                         # Left
                    here-=spd #location
                    if 675 <= here <= 760 and y == zamin:
                        here = 760
                    else:
                        world(False)
                        match count:
                            case 1: move_left(pygame.transform.flip(mario04, True, False)); count = 2
                            case 2: move_left(pygame.transform.flip(mario05, True, False)); count = 3
                            case 3: move_left(pygame.transform.flip(mario06, True, False)); count = 1
                        x-=spd

                if keys[pygame.K_s]:                                                                # Down
                    move_bhm(mario01)
                
                # cheat -> active & inactive
                if keys[pygame.K_UP] and not cheat:
                    cheat = True
                if keys[pygame.K_DOWN] and cheat:
                    cheat = False
                    m, j, e, n = False, False, False, False #Cheat mjen -_-

                if cheat: # Mavarede Cheat
                    # cheat -> mjen or MJEN
                    if keys[pygame.K_m] and not m and not j and not e and not n:
                        m=True
                        print("m")
                    if keys[pygame.K_j] and m and not j and not e and not n:
                        j=True
                        print("j")
                    if keys[pygame.K_e] and m and j and not e and not n:
                        e=True
                        print("e")
                    if keys[pygame.K_n] and m and j and e and not n:
                        n=True
                        print("n")
                    if keys[pygame.K_r]:
                        m, j, e, n = False, False, False, False #Cheat mjen -_-
                        print("Reset")
                    if keys[pygame.K_UP] and m and j and e and n:
                        print("mecheat = True")

                    if keys[pygame.K_KP_5]: #SOGHOT -_-
                        while not y==zamin:
                            y+=1
                            move_bhm(pygame.transform.flip(mario01, True, True))
                            pygame.display.update()
                        move_bhm(mario01)

                    if keys[pygame.K_KP_4]: #LEFT
                        move_bhm(pygame.transform.flip(mario08, True, False))
                        x-=spd

                    if keys[pygame.K_KP_6]: #RIGHT
                        move_bhm(mario09)
                        x+=spd

                    if keys[pygame.K_KP_8]: #UP
                        move_bhm(mario07)
                        y-=spd

                    if keys[pygame.K_KP_2]: #DOWN
                        move_bhm(mario02)
                        y+=spd

                # Dastorat Bar Asase "here"
                if here >= 1000:
                    if 1040 <= here <= 1080:
                        keys = pygame.key.get_pressed()
                        if keys[pygame.K_e]:
                            print("Next")
                            break
                    if here >= 1500:
                        here = 1500
                        go = True
                    if here == 1500:
                        keys = pygame.key.get_pressed()
                        if keys[pygame.K_q]:
                            print("E N D")
                            break
                else:
                    if here <= 0:
                        here = 0

                        keys = pygame.key.get_pressed()
                        if keys[pygame.K_q]:
                            print("E N D")
                            break
                
                if not x<WIDTH-400:
                    x = WIDTH-400
                if not 0<x:
                    x = 0
                if not y<HEIGHT-70:
                    y = HEIGHT-70
                if not 0<y:
                    y = 0

                pygame.display.update()

        def end():
            global endoftheline
            win.fill((60, 0, 0))
            load(chz_image, 50, 390)
            ground()
            load(tpb_image, 500, 390)
            load(br2_image, 150, 85)
            load(br2_image, 200, 150)
            load(br2_image, 500, 50)
            load(bt_image, 250, 430)
            load(ll1_image, 700, 370)
            win.blit(font.render("E N D", True, WHITE), (WIDTH/2-30, HEIGHT/2-10))
            win.blit(font.render('Exit with "BackSpace"', True, WHITE), (WIDTH/2-110, HEIGHT/2+20))

            pygame.display.update()

            while True:
                keys = pygame.key.get_pressed()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                if keys[pygame.K_BACKSPACE]:
                    return True

        while not endoftheline:
            font = pygame.font.SysFont(fontl, 40)
            what = menu()
            if what:
                if what == "exit":
                    endoftheline = True
                    break
                font = pygame.font.SysFont(fontg, 30)
                world_1()
                end()
            else:
                help()
        print("\nEnd Game")
    except BaseException as err:
        print("Error: ", err)

def CSV(namecsv, delete, check=False):
    List = []
    with open(namecsv, "r", newline="") as data:
        read = csv.reader(data)
        for i in read:
            if delete.upper() in i:
                if check:
                    pass
            else:
                List.append(i)
    with open(namecsv, "w", newline="") as data:
        writer = csv.writer(data)
        for i in List:
                writer.writerow(i)

def newCSV(namecsv, delete, replace):
    List = []
    with open(namecsv, "r", newline="") as data:
        read = csv.reader(data)
        for i in read:
            if str(delete) == i[0]:
                List.append([delete, replace])
            else:
                List.append(i)
    with open(namecsv, "w", newline="") as data:
        writer = csv.writer(data)
        for i in List:
            writer.writerow(i)

def checking(path):
    global ex_file, selected_color, info_text, file_explorer, text
    path = path.upper()
    if Path(path).exists():
        Update()
        if path in games:
            file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (128, 128))
            selected_color = RED
            info_text = "this file exists +_+"
            ex_file = 3
        elif path == "":
            file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (128, 128))
            selected_color = YELLOW
            info_text = "The box must not be empty."
            ex_file = 3
        elif path.endswith(".EXE"):
            file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}double-tick-100.png"), (128, 128))
            selected_color = GREEN
            info_text = "this file has no issues for addition :)"
            ex_file = 2
        else:
            file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (128, 128))
            ex_file = 3
            selected_color = (255, 0, 0)
            info_text = 'The file name must end with ".exe"'
    else:
        file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (128, 128))
        ex_file = 3
        selected_color = (255, 0, 0)
        info_text = "this file does not exist -_-" # or invalid character ?

def Load_Settings():
    global settings, set_display_type, set_random_color, set_default_games, set_close, set_game_time, set_timer, set_game_info, count, name
    global me_mouse_pos, me_settings_access
    if not Path(f"{main_path}settings_1.csv").exists():
        with open(f"{main_path}settings_1.csv", "w", newline="") as file: # create settings file
            writer = csv.writer(file)
            for i in range(12): # 0, 1, 2, 3, ..., 11
                if i == 10:
                    continue
                match i:
                    case 0: writer.writerow([f"1{i}", 0]) # Settings = False
                    case 1: writer.writerow([i, 0]) # display type = normal = False
                    case 2: writer.writerow([i, 0]) # Menu Random Colors = False
                    case 3: writer.writerow([i, 1]) # Default Games = True
                    case 4: writer.writerow([i, 0]) # Close the application after running = False
                    case 5: writer.writerow([i, 1]) # Game Timer = True
                    case 6: writer.writerow([i, 0]) # set_timer = Automatic = False
                    case 7: writer.writerow([i, 0]) # Display Game Information = False
                    case 8: writer.writerow([i, "New User"]) # name = New User
                    case 9: writer.writerow([i, 0]) # Mouse Pos = False
                    case 11: writer.writerow([i, 0]) # Settings Access = False

    with open(f"{main_path}settings_1.csv", "r", newline="") as file:
        reader = csv.reader(file)
        count = 0
        for i in reader:
            count+=1
            if count == 9:
                i = [int(i[0]), str(i[1])] # string
            else:
                i = [int(i[0]), int(i[1])] # integer
            match i[0]:
                case 10: settings = i[1]
                case 1: set_display_type = i[1]
                case 2: set_random_color = i[1]
                case 3: set_default_games = i[1]
                case 4: set_close = i[1]
                case 5: set_game_time = i[1]
                case 6: set_timer = i[1]
                case 7: set_game_info = i[1]
                case 8: name = [i[1], (len(i[1])-1)*25]
                case 9: me_mouse_pos = i[1]
                case 11: me_settings_access = i[1]
        count = 0
Load_Settings()
if set_game_time and not(set_timer): # RIGHT MENU (main = True)
    run_time = True
    itimer = pygame.transform.scale(pygame.image.load(f"{main_path}pause.512.png"), (64, 64))
else:
    itimer = pygame.transform.scale(pygame.image.load(f"{main_path}play.512.png"), (64, 64))

def Load_Games():
    global settings, games, num_games, game_info
    if not Path(f"{main_path}games.csv").exists():
        with open(f"{main_path}games.csv", "w"):
            settings = False        # why?
    if settings:
        games = []                  # why?
        game_info = []              # why?
        with open(f"{main_path}games.csv", "r", newline="") as file:
            reader = csv.reader(file)
            for i in reader:
                if not Path(i[1]).exists(): # G path -> exist?
                    continue
                games.append(i[1].upper())
                game_info.append([i[0], i[1], i[3], pygame.transform.scale(pygame.image.load(i[2]), (64, 64)), pygame.transform.scale(pygame.image.load(i[2]), (50, 50))])
        num_games = len(games)
Load_Games()

def Update():
    global games
    games = []
    with open(f"{main_path}games.csv", "r", newline="") as file:
        reader = csv.reader(file)
        for i in reader:
            games.append(i[1].upper())

def COLOR(new, speed=0.3):
    new = list(new)
    global background_color
    rgb = background_color
    run = True
    while run:
        if int(rgb[0]) == new[0]:                            # red
            pass
        elif rgb[0] < new[0]:
            if not (int(rgb[0]) == new[0]):
                rgb = [rgb[0]+speed, rgb[1], rgb[2]]
        else:
            if not (int(rgb[0]) == new[0]):
                rgb = [rgb[0]-speed, rgb[1], rgb[2]]
        if int(rgb[1]) == new[1]:                            # green
            pass
        elif rgb[1] < new[1]:
            if not (int(rgb[1]) == new[1]):
                rgb = [rgb[0], rgb[1]+speed, rgb[2]]
        else:
            if not (int(rgb[1]) == new[1]):
                rgb = [rgb[0], rgb[1]-speed, rgb[2]]
        if int(rgb[2]) == new[2]:                            # blue
            pass
        elif rgb[2] < new[2]:
            if not (int(rgb[2]) == new[2]):
                rgb = [rgb[0], rgb[1], rgb[2]+speed]
        else:
            if not (int(rgb[2]) == new[2]):
                rgb = [rgb[0], rgb[1], rgb[2]-speed]
        if new == [int(rgb[0]), int(rgb[1]), int(rgb[2])]:
            run = False
        else:
            background_color = [int(rgb[0]), int(rgb[1]), int(rgb[2])]
            win.fill(background_color)
            pygame.display.update()

def choice_color():
    global new, check_color
    tnow = time.time() - start_time
    seconds = int(tnow % 60)
    if (seconds % 5) == 0:
        check_color = True
    if (seconds % 5) == 1 and check_color:
        # new = random.choice([WHITE, (150, 150, 150), RED, GREEN, BLUE, YELLOW]) # xolor
        new = (random.choice(ran), random.choice(ran), random.choice(ran)) # xolor
        check_color = False

def timer():
    global seconds, minutes, hour, elapsed_time, time_string
    elapsed_seconds = int(elapsed_time)
    hour = elapsed_seconds // 3600
    minutes = (elapsed_seconds % 3600) // 60
    seconds = elapsed_seconds % 60
    time_string = f"Timer:{hour:02}:{minutes:02}:{seconds:02}"

def run_game(code):
    if Path(game_info[code][1]).exists():
        subprocess.Popen([game_info[code][1]], shell=True)
    else:
        Load_Games()
        print("Game not exists")

if settings:
    main = True
    Floading = False

while run:
    clock.tick(120)
    win.fill(background_color)
    mouse_pos = pygame.mouse.get_pos()
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_ESCAPE]:
        pygame.quit()

    if set_game_time and run_time and not main: # why? 
        elapsed_time = time.time() - start_time
        timer()

    if settings: # -> def COLOR(new): ...
        rgb = background_color
        if int(rgb[0]) == new[0]:                            # red
            pass
        elif rgb[0] < new[0]:
            if not (int(rgb[0]) == new[0]):
                rgb = [rgb[0]+1, rgb[1], rgb[2]]
        else:
            if not (int(rgb[0]) == new[0]):
                rgb = [rgb[0]-1, rgb[1], rgb[2]]
        if int(rgb[1]) == new[1]:                            # green
            pass
        elif rgb[1] < new[1]:
            if not (int(rgb[1]) == new[1]):
                rgb = [rgb[0], rgb[1]+1, rgb[2]]
        else:
            if not (int(rgb[1]) == new[1]):
                rgb = [rgb[0], rgb[1]-1, rgb[2]]
        if int(rgb[2]) == new[2]:                            # blue
            pass
        elif rgb[2] < new[2]:
            if not (int(rgb[2]) == new[2]):
                rgb = [rgb[0], rgb[1], rgb[2]+1]
        else:
            if not (int(rgb[2]) == new[2]):
                rgb = [rgb[0], rgb[1], rgb[2]-1]
        if new == [int(rgb[0]), int(rgb[1]), int(rgb[2])]:
            run = False
        else:
            background_color = [int(rgb[0]), int(rgb[1]), int(rgb[2])]
            whycolor = (255-background_color[0], 255-background_color[1], 255-background_color[2])

    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            if mjen[0]:
                if (60 < mouse_pos[0] < 110) and (390 < mouse_pos[1] < 440): # Super Mario
                    Super_Mario()
                    pygame.display.set_caption("Game Launcher")
                if (400 < mouse_pos[0] < 710) and (60 < mouse_pos[1] < 80):
                    if me_settings_access:
                        newCSV(f"{main_path}settings_1.csv", 11, 0)
                    else:
                        newCSV(f"{main_path}settings_1.csv", 11, 1)
                    me_settings_access = not me_settings_access
                if (60 < mouse_pos[0] < 410) and (60 < mouse_pos[1] < 80):
                    if me_mouse_pos:
                        newCSV(f"{main_path}settings_1.csv", 9, 0)
                    else:
                        newCSV(f"{main_path}settings_1.csv", 9, 1)
                    me_mouse_pos = not me_mouse_pos
                if (690 < mouse_pos[0] < 740) and (390 < mouse_pos[1] < 440): # Exit
                    mjen[0] = False
                    main = True

            if main:
                if ((5 <= mouse_pos[0] <= 710) and (65 <= mouse_pos[1] <= 495)): # GAME MENU
                    if not(code == ""):
                        if event.button == 3: # DETAILS
                            check_tf = True
                            details_left = True
                            main = False
                        else:
                            try:
                                subprocess.Popen([game_info[code][1]], shell=False)
                                # 5 seconds ?
                            except:
                                print("Error: What?")
                            if set_close:
                                exit()
                if ((715 <= mouse_pos[0] <= WIDTH-2) and (1 <= mouse_pos[1] < 80)) and set_game_time and set_timer: # TIMER
                    if run_time:
                        elapsed_time = time.time() - start_time
                        itimer = pygame.transform.scale(pygame.image.load(f"{main_path}play.512.png"), (64, 64))
                        # run_time = False
                    else:
                        start_time = time.time() - elapsed_time
                        itimer = pygame.transform.scale(pygame.image.load(f"{main_path}pause.512.png"), (64, 64))
                        # run_time = True
                    run_time = not run_time
                if ((5 <= mouse_pos[0] <= 45) and (9 <= mouse_pos[1] < 50)): # Rename
                    change_name = True
                    main = False
                if ((715 <= mouse_pos[0] <= WIDTH-2) and (85 <= mouse_pos[1] < 150)): # SETTINGs
                    main = False
                    Manual_Settings = True
                    new = (100, 0, 0) # xolor
                if ((715 <= mouse_pos[0] <= WIDTH-2) and (150 <= mouse_pos[1] < 220)): # CMD
                    main = False
                    cmd = True
                    new = (0, 85, 0) # xolor
                if ((715 <= mouse_pos[0] <= WIDTH-2) and (220 <= mouse_pos[1] < 280)): # ADD
                    add = True
                    main = False
                    new = (100, 0, 100) # xolor
                if ((715 <= mouse_pos[0] <= WIDTH-2) and (280 <= mouse_pos[1] < 360)): # REFRESH
                    Load_Games()
                if ((715 <= mouse_pos[0] <= WIDTH-2) and (360 <= mouse_pos[1] < 420)): # details_right
                    details_right = True
                    check_tf = False
                    info_text = ""
                    main = False
                    icon_set = 79
                    add_value = 1
                    count = 1
                    ex_file = 0 # control
                elif ((715 <= mouse_pos[0]) and (mouse_pos[1] >= 420)): # Exit
                    exit()

            if Fsettings:
                if (200 <= mouse_pos[1] <= 250): # number 1
                    Automaic_Settings = True
                    Fsettings = False
                    new = (0, 150, 0) #xolor -_-
                if (270 <= mouse_pos[1] <= 300): # number 2 settings = 1
                    Manual_Settings = True
                    Fsettings = False
                    new = (0, 150, 150) #xolor -_-
                if not Fsettings:
                    settings = 1
                    icolor = 255

            if Manual_Settings:
                # X = not X ????????????
                if 100 <= mouse_pos[1] <= 150: # 1
                    if set_display_type:
                        newCSV(f"{main_path}settings_1.csv", 1, 0)
                        set_display_type = 0
                    else:
                        newCSV(f"{main_path}settings_1.csv", 1, 1)
                        set_display_type = 1
                elif 150 <= mouse_pos[1] <= 200: # 2
                    if set_random_color:
                        newCSV(f"{main_path}settings_1.csv", 2, 0)
                        set_random_color = False
                    else:
                        newCSV(f"{main_path}settings_1.csv", 2, 1)
                        set_random_color = True
                elif 200 <= mouse_pos[1] <= 250: # 3
                    if set_default_games:
                        newCSV(f"{main_path}settings_1.csv", 3, 0)
                        set_default_games = 0
                    else:
                        newCSV(f"{main_path}settings_1.csv", 3, 1)
                        set_default_games = 1
                elif 250 <= mouse_pos[1] <= 300: # 4
                    if set_close:
                        newCSV(f"{main_path}settings_1.csv", 4, 0)
                        set_close = 0
                    else:
                        newCSV(f"{main_path}settings_1.csv", 4, 1)
                        set_close = 1
                elif 300 <= mouse_pos[1] <= 350: # 5
                    if set_game_time:
                        elapsed_time = time.time() - start_time
                        newCSV(f"{main_path}settings_1.csv", 5, 0)
                        set_game_time = False
                        run_time = False
                    else:
                        start_time = time.time() - elapsed_time
                        newCSV(f"{main_path}settings_1.csv", 5, 1)
                        set_game_time = True
                        run_time = True
                elif 350 <= mouse_pos[1] <= 400 and set_game_time: # 6 | False = Auto && True = Manual
                    if set_timer:
                        itimer = pygame.transform.scale(pygame.image.load(f"{main_path}play.512.png"), (64, 64))
                        newCSV(f"{main_path}settings_1.csv", 6, 0)
                        set_timer = False
                        run_time = False
                    else:
                        itimer = pygame.transform.scale(pygame.image.load(f"{main_path}pause.512.png"), (64, 64))
                        newCSV(f"{main_path}settings_1.csv", 6, 1)
                        set_timer = True
                        run_time = True
                elif 400 <= mouse_pos[1] <= 450: # 7
                    if set_game_info:
                        newCSV(f"{main_path}settings_1.csv", 7, 0)
                        set_game_info = 0
                    else:
                        newCSV(f"{main_path}settings_1.csv", 7, 1)
                        set_game_info = 1
                elif HEIGHT-50 <= mouse_pos[1] <= HEIGHT:
                    Manual_Settings = False
                    main = True
                    newCSV(f"{main_path}settings_1.csv", 10, 1)
                    new = main_color

                if set_game_time and not(set_timer):
                    run_game = True

            if add:
                if ((340 <= mouse_pos[0] <= 460) and (250 <= mouse_pos[1] <= 370)): # Add Game
                    exists = False
                    if Path(text).exists() and text != "":
                        with open(f"{main_path}games.csv", "r", newline="") as file:
                            readerF = csv.reader(file)
                            num = []
                            for i in readerF:
                                num.append(i[0])
                                if text.upper() == i[1]:
                                    selected_color = RED
                                    info_text = "this file exists +_+ -_-"
                                    exists = True
                                    break
                        if not exists:
                            if text.endswith(".exe"):
                                file_number = 1
                                for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]:
                                    if not(str(i) in num):
                                        file_number = i
                                        break
                                with open(f"{main_path}games.csv", "+a", newline="") as file:
                                    filename = text[text.rfind("\\")+1:text.rfind(".")]
                                    if "/" in filename:
                                        filename = text[text.rfind("/")+1:text.rfind(".")]
                                    path = f"{main_path}file-500.png" # FIND GAME ICON
                                    csv.writer(file).writerow([file_number, text.upper(), path, filename])
                                    selected_color = GREEN
                                    info_text = "File Added :)"
                            else:
                                checking(text)
                    else:
                        checking(text)
                if ((620 <= mouse_pos[0] <= 720) and (250 <= mouse_pos[1] <= 370)): # trash -_-
                    file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (128, 128))
                    ex_file = 3
                    exists = False
                    with open(f"{main_path}games.csv", "r", newline="") as file:
                        readerF = csv.reader(file)
                        for i in readerF:
                            if text.upper() == i[1].upper():
                                exists = True
                                break
                    if exists:
                        CSV(f"{main_path}games.csv", text.upper())
                        selected_color = RED
                        info_text = "Deleted ..."
                    elif text == "":
                        selected_color = YELLOW
                        info_text = "The box must not be empty."
                    else:
                        selected_color = YELLOW
                        info_text = "File not found"
                if ((50 <= mouse_pos[0] <= 180) and (250 <= mouse_pos[1] <= 370)): # File Explorer
                    text = filedialog.askopenfilename()
                    checking(text)
                if 450 <= mouse_pos[1]: # Exit
                    add = False
                    main = True
                    file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (128, 128))
                    info_text = ""
                    text = ""
                    ex_file = 1
                    new = main_color
                if input_box.collidepoint(event.pos):
                    active = not active
                else:
                    active = False
                color = color_active if active else color_inactive

            if change_icon_tf:
                if (555 <= mouse_pos[0] <= 670) and (240 <= mouse_pos[1] <= 355): # S B M T
                    if not TrueFalse[0]:
                        selected_color = RED
                        info_text = "Select an icon from the previous page (RC)"
                    elif not TrueFalse[1]:
                        info_text = "Select an picture from the file manager"
                    else:
                        ex_file = game_info[code][0]
                        List = []
                        with open(f"{main_path}games.csv", "r", newline="") as file:
                            reader = csv.reader(file)
                            for i in reader:
                                if i[0] == ex_file: # and not text == i[2] ?
                                    if not (i[2] == text):
                                        icon_path = main_path+"ICONS\\"
                                        if not Path(icon_path).exists():
                                            Path(icon_path).mkdir()
                                        if not (i[2] == f"{main_path}file-500.png"):
                                            os.remove(Path(i[2]))
                                        shutil.copy(text, icon_path)
                                        List.append([i[0], i[1], f"{icon_path}{text[text.rfind("/")+1:]}", i[3]])
                                else:
                                    List.append(i)
                        with open(f"{main_path}games.csv", "w", newline="") as file:
                            writer = csv.writer(file)
                            for i in List:
                                writer.writerow(i)
                        List = []
                        Load_Games() # Update
                        info_text = "icon change successful."
                if ((60 <= mouse_pos[0] <= 380) and (130 <= mouse_pos[1] <= 160)) or ((512 <= mouse_pos[0] <= 690) and (45 <= mouse_pos[1] <= 185)):
                    text = filedialog.askopenfilename()
                    if not text:
                        info_text = "you have not selected anything"
                    elif text.endswith(".jpg") or text.endswith(".png"):
                        try:
                           your_picture[1] = pygame.transform.scale(pygame.image.load(text), (128, 128))
                           TrueFalse[1] = True
                        except BaseException as err:
                            info_text = f"Error: {err}"
                    else:
                        info_text = 'The file name must end with ".png" or ".jpg"'
                if HEIGHT-50 <= mouse_pos[1] <= HEIGHT: # EXIT
                    change_icon_tf = False
                    details_right = True
                    info_text = ""
                    ex_file = 0

            if details_left:
                if ((550 <= mouse_pos[0] <= 760) and (20 <= mouse_pos[1] <= 40)): # Delete Game
                    CSV(f"{main_path}games.csv", game_info[code][0])
                    details_left = False
                    main = True
                    Load_Games()
                if HEIGHT-50 <= mouse_pos[1] <= HEIGHT:
                    if ex_file == 4:
                        details_left = False
                        details_right = True
                        info_text = ""
                        ex_file = 0
                    else:
                        details_left = False
                        main = True
                        add_value = 1.09
                        check_tf = True

            if details_right:
                if (25 <= mouse_pos[1] <= 45):
                    if (75 <= mouse_pos[0] <= 230): # Change icon
                        change_icon_tf = True
                        details_right = False
                        info_text = ""
                    if (350 <= mouse_pos[0] <= 450): # Rename
                        details_right = False
                        rename_name = True
                        TrueFalse = [False, False]
                        info_text = ""
                        text = ""
                        ex_file = 0
                    if (540 <= mouse_pos[0] <= 765): # open file location
                        if ex_file == 44:
                            info_text = "Select an icon (Right Click)"
                        else:
                            try:
                                os.startfile(Path(game_info[ex_file][1]).parent)
                                info_text = "Opened ..."
                            except:
                                info_text = "you did not choice any file."
                if ((0 <= mouse_pos[0] <= WIDTH) and (65 <= mouse_pos[1] < 450)):
                    if ex_file:
                        if not(code == ""):
                            if event.button == 1:
                                check_tf = True
                                details_left = True
                                details_right = False
                                ex_file = 4
                            else:
                                your_picture[0] = pygame.transform.scale(game_info[code][3], (128, 128)) # Old Picture Load
                                info_text = f"Selected: {game_info[code][2]}"
                                TrueFalse[0] = True
                                check_tf = True
                                ex_file = code
                    else:
                        ex_file = 44
                if (HEIGHT-50 <= mouse_pos[1] <= HEIGHT) or keys[pygame.K_END]:
                    if ex_file:
                        your_picture = [pygame.transform.scale(pygame.image.load(f"{main_path}python-100.png"), (128, 128)), pygame.transform.scale(pygame.image.load(f"{main_path}python-100.png"), (128, 128))]
                        details_right = False
                        main = True
                        TrueFalse = [False, False]
                        add_value = 1.09
                        ex_file = 1
                        text = ""
                        info_text = ""
                    else:
                        ex_file = 44

        if change_name:
            if keys[pygame.K_END]: # Exit 1
                change_name = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if 450 <= mouse_pos[1]: # Exit 2
                    change_name = False
                if ((210 <= mouse_pos[0] <= 340) and (210 <= mouse_pos[1] <= 335)): # SBT
                    if text == "":
                        selected_color = YELLOW
                        info_text = "The box must not be empty."
                    elif 14 < len(text):
                        selected_color = RED
                        info_text = f"Maximum Characters = 14 | Your Name: {len(text)}"
                    else:
                        newCSV(f"{main_path}settings_1.csv", 8, text)
                        name = [text, (len(text)-1)*25]
                        selected_color = GREEN
                        info_text = "Rename successful :)"
                if ((460 <= mouse_pos[0] <= 590) and (210 <= mouse_pos[1] <= 335)): # DLT
                    if text == "":
                        selected_color = YELLOW
                        info_text = "The box must not be empty."
                    else:
                        text = ""
                        selected_color = RED
                        info_text = "Deleted ..."
                if input_box.collidepoint(event.pos):
                    active = not active
                else:
                    active = False
                color = color_active if active else color_inactive
            if not change_name:
                input_box = pygame.Rect(100, 110, 600, 48)
                main = True
                info_text = ""
                text = ""

        if rename_name:
            # if keys[pygame.K_END] or ((event.type == pygame.MOUSEBUTTONDOWN) and (450 <= mouse_pos[1])): # Exit
            if keys[pygame.K_END]: # Exit 1
                rename_name = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if 450 <= mouse_pos[1]: # Exit 2
                    rename_name = False
                if ((210 <= mouse_pos[0] <= 340) and (210 <= mouse_pos[1] <= 335)): # SUBM
                    if text == "":
                        selected_color = YELLOW
                        info_text = "The box must not be empty."
                    elif check_tf:
                        List = [True]
                        for i in ["/", "\\", ":", "*", "?", '"', "<", ">", "|"]: # invalid characters
                            if i in text:
                                info_text = f"Invalid Character: {i}"
                                List = [False]
                                break
                        if List[0]:
                            List = []
                            with open(f"{main_path}games.csv", "r", newline="") as file:
                                reader = csv.reader(file)
                                for i in reader:
                                    if i[0] == game_info[code][0]:
                                        List.append([i[0], i[1], i[2], text])
                                    else:
                                        List.append(i)
                            with open(f"{main_path}games.csv", "w", newline="") as file:
                                writer = csv.writer(file)
                                for i in List:
                                    writer.writerow(i)
                            Load_Games() # Update
                            info_text = "Rename Successful."
                    else:
                        selected_color = RED
                        info_text = "Select an icon from the previous page (RC)"
                if ((460 <= mouse_pos[0] <= 590) and (210 <= mouse_pos[1] <= 335)): # TRSH
                    if text == "":
                        selected_color = YELLOW
                        info_text = "The box must not be empty."
                    else:
                        text = ""
                        selected_color = RED
                        info_text = "Deleted ..."
                if input_box.collidepoint(event.pos):
                    active = not active
                else:
                    active = False
                color = color_active if active else color_inactive
            if not rename_name:
                details_right = True
                info_text = ""
                text = ""
                input_box = pygame.Rect(100, 110, 600, 48)

        if cmd:
            if keys[pygame.K_END]: # Exit 1
                cmd = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if 450 <= mouse_pos[1]: # Exit 2
                    cmd = False
                if ((110 <= mouse_pos[0] <= 240) and (190 <= mouse_pos[1] <= 320)): # Left -> chk bx
                    if text == "":
                        selected_color = YELLOW
                        info_text = "The box must not be empty."
                    else:
                        match text.upper():
                            case "MJEN": selected_color = GREEN; info_text = "MJEN"
                            case "BHM": selected_color = BLUE; info_text = text # why? -_-
                if ((330 <= mouse_pos[0] <= 470) and (190 <= mouse_pos[1] <= 320)): # Center -> CMD
                    if text == "":
                        selected_color = YELLOW
                        info_text = "The box must not be empty."
                    else:
                        match text.upper():
                            # selected_color = ???
                            case "GO TO HOME": # M.J.E.N -_- +_+
                                if name[0] == "M.J.E.N":
                                    # mjen[0] = not mjen[0]
                                    mjen[0] = True
                                    cmd = False
                                    # selected_color = whycolor
                                    # if mjen[0]:
                                    #     info_text = f"Hi {name[0]}"
                                    # else:
                                    #     info_text = f"Bye {name[0]}"
                            case "DIRTY":
                                dirty = pygame.transform.scale(pygame.image.load(f"{main_path}dirty.png"), (WIDTH, HEIGHT))
                                mjen[2] = not mjen[2]
                            case "MJENBHM": info_text = "HDN CND" #; selected_color = YELLOW
                if ((585 <= mouse_pos[0] <= 680) and (190 <= mouse_pos[1] <= 320)): # Right -> Trash
                    if text == "":
                        selected_color = YELLOW
                        info_text = "The box must not be empty."
                    else:
                        text = ""
                        selected_color = RED
                        info_text = "Deleted ..."
                if input_box.collidepoint(event.pos):
                    active = not active
                else:
                    active = False
                color = color_active if active else color_inactive
            if not cmd:
                if not mjen[0]:
                    main = True
                    new = main_color
                selected_color = WHITE # why?
                info_text = ""
                text = ""

        if details_right:
            if keys[pygame.K_END]: # Exit 1
                details_right = False
                main = True

        if event.type == pygame.KEYDOWN:
            if cmd or rename_name or change_name:
                if active:
                    if event.key == pygame.K_RETURN:
                        print("ENTER?\n", text)
                    elif event.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                    else:
                        info_text = ""
                        text += event.unicode
            if add:
                if active:
                    if event.key == pygame.K_RETURN:
                        checking(text)
                    elif event.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                    else:
                        info_text = ""
                        file_explorer = pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (128, 128))
                        ex_file = 1
                        text += event.unicode

        if event.type == pygame.QUIT:
            print("EXIT")
            pygame.quit()

    if mjen[0]:
        new = (155, 155, 155)
        win.blit(me_bg_box, (nw-5, nw-5))

        if me_mouse_pos:
            win.blit(fontL.render("ON", True, GREEN), (260, 60))
            win.blit(switch_on, (310, 45))
            if (0 == mouse_pos[0]) or (799 == mouse_pos[0]) or (0 == mouse_pos[1]) or (499 == mouse_pos[1]): # Mouse String
                pass
            elif (650 < mouse_pos[0]) and (470 < mouse_pos[1]):
                win.blit(fontL.render(f"X: {mouse_pos[0]} Y:{mouse_pos[1]}", True, WHITE), (mouse_pos[0]-140, mouse_pos[1]-20))
            elif 650 < mouse_pos[0]:
                win.blit(fontL.render(f"X: {mouse_pos[0]} Y:{mouse_pos[1]}", True, WHITE), (mouse_pos[0]-140, mouse_pos[1]))
            elif 470 < mouse_pos[1]:
                win.blit(fontL.render(f"X: {mouse_pos[0]} Y:{mouse_pos[1]}", True, WHITE), (mouse_pos[0], mouse_pos[1]-20))
            else:
                win.blit(fontL.render(f"X: {mouse_pos[0]} Y:{mouse_pos[1]}", True, WHITE), (mouse_pos[0], mouse_pos[1]))
        else:
            win.blit(switch_off, (310, 45))
            win.blit(fontL.render("OFF", True, RED), (260, 60))

        if me_settings_access:
            win.blit(switch_on, (650, 45))
            win.blit(fontL.render("ON", True, GREEN), (600, 60))
        else:
            win.blit(switch_off, (650, 45))
            win.blit(fontL.render("OFF", True, RED), (600, 60))

        win.blit(fontL.render("Mouse Position:", True, WHITE), (60, 60))
        win.blit(fontL.render("Settings Access:", True, WHITE), (400, 60))

        if (690 < mouse_pos[0] < 740) and (390 < mouse_pos[1] < 440): # Exit
            win.blit(pygame.transform.scale(home, (40, 40)), (695, 395))
        else:
            win.blit(home, (690, 390))

        if (60 < mouse_pos[0] < 110) and (390 < mouse_pos[1] < 440): # Super Mario
            win.blit(pygame.transform.scale(super_mario_icon, (40, 40)), (65, 395))
        else:
            win.blit(super_mario_icon, (60, 390))

    if Floading:
        win.blit(font.render("Loading...", True, (icolor, icolor, icolor)), (WIDTH/2-70, HEIGHT/2))
        if icolor == 0:
            check_tf = False
        if icolor == 255:
            check_tf = True
            count+=1
            if count == 2: # white loading * count
                Floading = False
                after_Floading = True
                count = 0
                rgb = background_color
        if check_tf: # white -> black
            icolor-=1
        else: # black -> white
            icolor+=1

    if after_Floading:
        win.blit(font.render("Loading...", True, (icolor, icolor, icolor)), (WIDTH/2-70, HEIGHT/2+count))
        count+=1
        icolor-=1.3
        if (icolor-1.3 < 0): # ...  or (rgb == (0, 0, 0)) ?
            after_Floading = False
            Fsettings = True
            rgb = (0, 0, 0)
            # check_tf -> True | <Floading>
        if not (rgb[0] == 0):               # red
            rgb = [rgb[0]-1, rgb[1], rgb[2]]
        if not (rgb[1] == 0):               # green
            rgb = [rgb[0], rgb[1]-1, rgb[2]]
        if not (rgb[2] == 0):               # blue
            rgb = [rgb[0], rgb[1], rgb[2]-1]
        background_color = rgb # update bg clr

    if Fsettings:
        background_color = rgb # update bg clr
        if not (rgb[0] == selected_color[0]):               # red
            rgb = [rgb[0]+1, rgb[1], rgb[2]]
        if not (rgb[1] == selected_color[1]):               # green
            rgb = [rgb[0], rgb[1]+1, rgb[2]]
        if not (rgb[2] == selected_color[2]):               # blue
            rgb = [rgb[0], rgb[1], rgb[2]+1]
        if check_tf:
            if icolor == 254:
                check_tf = False
            else:
                icolor+=2
            if not (icolor == 0):
                icolor-=2
        win.blit(font.render("Settings...", True, (icolor, icolor, icolor)), (50, 50))
        win.blit(font.render("Press Number 1 or 2 to apply settings", True, (icolor, icolor, icolor)), ((50, HEIGHT-100)))
        win.blit(font.render('Press "ESC" to exit', True, (icolor, icolor, icolor)), ((50, HEIGHT-50)))
        if (200 <= mouse_pos[1] <= 250):
            win.blit(font.render("1. Automaic Settings (Default)", True, (icolor, 200, icolor)), ((100, HEIGHT/2-50)))
        else:
            win.blit(font.render("1. Automaic Settings (Default)", True, (icolor, icolor, icolor)), ((100, HEIGHT/2-50)))
        if (270 <= mouse_pos[1] <= 300):
            win.blit(font.render("2. Malual Settings", True, (icolor, 200, icolor)), ((100, HEIGHT/2+20)))
        else:
            win.blit(font.render("2. Malual Settings", True, (icolor, icolor, icolor)), ((100, HEIGHT/2+20)))

        if keys[pygame.K_1]:
            settings = 1
            Automaic_Settings = True
            Fsettings = False
            rgb = background_color
            new = (0, 150, 0) #xolor -_-
            icolor = 255

        if keys[pygame.K_2]:
            settings = 1
            Manual_Settings = True
            Fsettings = False
            new = (0, 150, 150) #xolor -_-
            icolor = 255

    if Automaic_Settings:
        if not (icolor == 0):
            icolor-=1
        win.blit(font.render("The settings were successfully applied :)", True, (icolor, icolor, icolor)), (10, HEIGHT/2))
        win.blit(font.render("Press Enter to continue ...", True, (icolor, icolor, icolor)), (10, HEIGHT/2+50))

        if keys[pygame.K_RETURN]:
            Automaic_Settings = False
            main = True
            newCSV(f"{main_path}settings_1.csv", 10, 1)
            COLOR(main_color)
            start_time = time.time()

    if Manual_Settings:
        if keys[pygame.K_RETURN]:
            Manual_Settings = False
            main = True
            newCSV(f"{main_path}settings_1.csv", 10, 1)
            COLOR(main_color) # -_-
            new = main_color
        if keys[pygame.K_END]:
            Manual_Settings = False
            main = True
            newCSV(f"{main_path}settings_1.csv", 10, 1)
            new = main_color
        if 450 <= mouse_pos[1]: # Exit
            win.blit(font.render('Press "Enter" or Click here To continue', True, RED), (50, HEIGHT-50))
        else:
            win.blit(font.render('Press "Enter" or Click here To continue', True, YELLOW), (50, HEIGHT-50))
        
        win.blit(font.render("Manual Settings...", True, YELLOW), (50, 25))
        if 100 <= mouse_pos[1] <= 150 and me_settings_access: # 1
                if set_display_type:
                    selected_color = GREEN
                    selected_color_yesno = YELLOW
                else:
                    selected_color = YELLOW
                    selected_color_yesno = GREEN
                win.blit(font.render("1. Display Type:", True, GREEN), (100, 100))
                win.blit(font.render("Normal", True, selected_color), (373, 100))
                win.blit(font.render(" SM", True, selected_color_yesno), (504, 100))
                win.blit(font.render("2. Menu Random Colors", True, WHITE), (100, 150))
                win.blit(font.render("3. Default Games", True, WHITE), (100, 200))
                win.blit(font.render("4. Close the application after running", True, WHITE), (100, 250))
                win.blit(font.render("5. Game Timer", True, WHITE), (100, 300))
                win.blit(font.render("    Timer: Automatic Manual", True, WHITE), (100, 350))
                win.blit(font.render("6. Display Game Information", True, WHITE), (100, 400))
        elif 150 <= mouse_pos[1] <= 200: # 2
                if set_random_color:
                    selected_color = GREEN
                else:
                    selected_color = RED
                win.blit(font.render("1. Display Type: Normal  SM", True, WHITE), (100, 100))
                win.blit(font.render("2. Menu Random Colors", True, selected_color), (100, 150))
                win.blit(font.render("3. Default Games", True, WHITE), (100, 200))
                win.blit(font.render("4. Close the application after running", True, WHITE), (100, 250))
                win.blit(font.render("5. Game Timer", True, WHITE), (100, 300))
                win.blit(font.render("    Timer: Automatic Manual", True, WHITE), (100, 350))
                win.blit(font.render("6. Display Game Information", True, WHITE), (100, 400))
        elif 200 <= mouse_pos[1] <= 250 and me_settings_access: # 3
                if set_default_games:
                    selected_color = GREEN
                else:
                    selected_color = RED
                win.blit(font.render("1. Display Type: Normal  SM", True, WHITE), (100, 100))
                win.blit(font.render("2. Menu Random Colors", True, WHITE), (100, 150))
                win.blit(font.render("3. Default Games", True, selected_color), (100, 200))
                win.blit(font.render("4. Close the application after running", True, WHITE), (100, 250))
                win.blit(font.render("5. Game Timer", True, WHITE), (100, 300))
                win.blit(font.render("    Timer: Automatic Manual", True, WHITE), (100, 350))
                win.blit(font.render("6. Display Game Information", True, WHITE), (100, 400))
        elif 250 <= mouse_pos[1] <= 300: # 4
                if set_close:
                    selected_color = GREEN
                else:
                    selected_color = RED
                win.blit(font.render("1. Display Type: Normal  SM", True, WHITE), (100, 100))
                win.blit(font.render("2. Menu Random Colors", True, WHITE), (100, 150))
                win.blit(font.render("3. Default Games", True, WHITE), (100, 200))
                win.blit(font.render("4. Close the application after running", True, selected_color), (100, 250))
                win.blit(font.render("5. Game Timer", True, WHITE), (100, 300))
                win.blit(font.render("    Timer: Automatic Manual", True, WHITE), (100, 350))
                win.blit(font.render("6. Display Game Information", True, WHITE), (100, 400))
        elif 300 <= mouse_pos[1] <= 350: # 5
                if set_game_time:
                    selected_color = GREEN
                else:
                    selected_color = RED
                win.blit(font.render("1. Display Type: Normal  SM", True, WHITE), (100, 100))
                win.blit(font.render("2. Menu Random Colors", True, WHITE), (100, 150))
                win.blit(font.render("3. Default Games", True, WHITE), (100, 200))
                win.blit(font.render("4. Close the application after running", True, WHITE), (100, 250))
                win.blit(font.render("5. Game Timer", True, selected_color), (100, 300))
                win.blit(font.render("    Timer: Automatic Manual", True, WHITE), (100, 350))
                win.blit(font.render("6. Display Game Information", True, WHITE), (100, 400))
        elif (350 <= mouse_pos[1] <= 400) and set_game_time: # 6
                if set_timer:
                    selected_color = YELLOW
                    selected_color_yesno = GREEN
                else:
                    selected_color = GREEN
                    selected_color_yesno = YELLOW
                win.blit(font.render("1. Display Type: Normal  SM", True, WHITE), (100, 100))
                win.blit(font.render("2. Menu Random Colors", True, WHITE), (100, 150))
                win.blit(font.render("3. Default Games", True, WHITE), (100, 200))
                win.blit(font.render("4. Close the application after running", True, WHITE), (100, 250))
                win.blit(font.render("5. Game Timer", True, WHITE), (100, 300))
                win.blit(font.render("    Timer:", True, GREEN), (100, 350))
                win.blit(font.render("Automatic", True, selected_color), (251, 350))
                win.blit(font.render("Manual", True, selected_color_yesno), (435, 350))
                win.blit(font.render("6. Display Game Information", True, WHITE), (100, 400))
        elif 400 <= mouse_pos[1] <= 450 and me_settings_access: # 7
                if set_game_info:
                    selected_color = GREEN
                else:
                    selected_color = RED
                win.blit(font.render("1. Display Type: Normal  SM", True, WHITE), (100, 100))
                win.blit(font.render("2. Menu Random Colors", True, WHITE), (100, 150))
                win.blit(font.render("3. Default Games", True, WHITE), (100, 200))
                win.blit(font.render("4. Close the application after running", True, WHITE), (100, 250))
                win.blit(font.render("5. Game Timer", True, WHITE), (100, 300))
                win.blit(font.render("    Timer: Automatic Manual", True, WHITE), (100, 350))
                win.blit(font.render("6. Display Game Information", True, selected_color), (100, 400))
        else:  # all -_-
            win.blit(font.render("1. Display Type: Normal  SM", True, WHITE), (100, 100))
            win.blit(font.render("2. Menu Random Colors", True, WHITE), (100, 150))
            win.blit(font.render("3. Default Games", True, WHITE), (100, 200))
            win.blit(font.render("4. Close the application after running", True, WHITE), (100, 250))
            win.blit(font.render("5. Game Timer", True, WHITE), (100, 300))
            win.blit(font.render("    Timer: Automatic Manual", True, WHITE), (100, 350))
            win.blit(font.render("6. Display Game Information", True, WHITE), (100, 400))

    if main:
        if set_random_color:
            choice_color()
        if set_game_time and (run_time or not(set_timer)):
            elapsed_time = time.time() - start_time
            timer()
        ## BOX
        pygame.draw.rect(win, whycolor, (5, 5, 80+name[1], 50), 5) # Name Box
        pygame.draw.rect(win, whycolor, (WIDTH/2, 5, WIDTH-WIDTH/2-85, 50), 5) # Timer Box
        pygame.draw.rect(win, WHITE, (0, 60, WIDTH-85, HEIGHT-60), 5) # Main Menu Box
        ## TEXT
        win.blit(font.render(name[0], True, BLACK), (55, 15))
        win.blit(font.render(time_string, True, BLACK), (WIDTH/2+60, 15))
        ## ICON
        win.blit(itime, ((WIDTH/2+5, 10)))
        if ((5 <= mouse_pos[0] <= 45) and (9 <= mouse_pos[1] < 50)): # Rename
            win.blit(pygame.transform.scale(iname, (60, 60)), ((0, 2)))
        else:
            win.blit(iname, ((5, 9)))
        if set_game_time and set_timer:
            if ((715 <= mouse_pos[0] <= WIDTH-2) and (1 <= mouse_pos[1] < 80)): # TIMER
                win.blit(pygame.transform.scale(itimer, (50, 50)), ((WIDTH-70, HEIGHT-490+right_manu_set)))
            else:
                win.blit(itimer, ((WIDTH-75, HEIGHT-500+right_manu_set)))
        if ((715 <= mouse_pos[0] <= WIDTH-2) and (85 <= mouse_pos[1] < 150)): # SETTINGs
            win.blit(pygame.transform.scale(isettings, (50, 50)), ((WIDTH-70, HEIGHT-425+right_manu_set)))
        else:
            win.blit(isettings, ((WIDTH-75, HEIGHT-430+right_manu_set)))
        if ((715 <= mouse_pos[0] <= WIDTH-2) and (150 <= mouse_pos[1] < 220)): # CMD
            win.blit(pygame.transform.scale(icmd, (48, 48)), ((WIDTH-70, HEIGHT-360+right_manu_set)))
        else:
            win.blit(icmd, ((WIDTH-70, HEIGHT-360+right_manu_set)))

        if ((715 <= mouse_pos[0] <= WIDTH-2) and (220 <= mouse_pos[1] < 280)): # ADD
            win.blit(pygame.transform.scale(iadd, (50, 50)), ((WIDTH-70, HEIGHT-290+right_manu_set)))
        else:
            win.blit(iadd, ((WIDTH-75, HEIGHT-300+right_manu_set)))

        if ((715 <= mouse_pos[0] <= WIDTH-2) and (280 <= mouse_pos[1] < 360)): # REFRESH
            win.blit(pygame.transform.scale(irefresh, (50, 50)), ((WIDTH-70, HEIGHT-215+right_manu_set)))
        else:
            win.blit(irefresh, ((WIDTH-75, HEIGHT-225+right_manu_set)))

        if ((715 <= mouse_pos[0] <= WIDTH-2) and (360 <= mouse_pos[1] < 420)): # details_right
            win.blit(pygame.transform.scale(idetails, (50, 50)), ((WIDTH-70, HEIGHT-150+right_manu_set)))
        else:
            win.blit(idetails, ((WIDTH-75, HEIGHT-160+right_manu_set)))

        if ((715 <= mouse_pos[0] <= WIDTH-2) and (420 <= mouse_pos[1] < HEIGHT-2)): # Exit
            win.blit(pygame.transform.scale(iexit, (50, 50)), ((WIDTH-70, HEIGHT-65)))
        else:
            win.blit(iexit, ((WIDTH-75, HEIGHT-75)))

        # MAIN MENU
        if num_games:
            space = 20
            space1 = 20
            space2 = 20
            space3 = 20
            space4 = 20
            c = 0
            for i in range(num_games): # max -> 8
                c+=1
                if 8 < c <= 16:
                    if (space1 <= mouse_pos[0] <= space1+icon_set) and (150 < mouse_pos[1] <= 230): # row 1
                        win.blit(game_info[i][4], (space1*add_value, icon_set*2))
                        code = i
                    else:
                        win.blit(game_info[i][3], (space1*add_value, icon_set*2))
                    space1+=icon_set
                elif 16 < c <= 24:
                    if (space2 <= mouse_pos[0] <= space2+icon_set) and (230 < mouse_pos[1] <= 300): # row 2
                        win.blit(game_info[i][4], (space2*add_value, icon_set*3))
                        code = i
                    else:
                        win.blit(game_info[i][3], (space2*add_value, icon_set*3))
                    space2+=icon_set
                elif 24 < c <= 32:
                    if (space3 <= mouse_pos[0] <= space3+icon_set) and (300 < mouse_pos[1] <= 390): # row 3
                        win.blit(game_info[i][4], (space3*add_value, icon_set*4))
                        code = i
                    else:
                        win.blit(game_info[i][3], (space3*add_value, icon_set*4))
                    space3+=icon_set
                elif 32 < c <= 40:
                    if (space4 <= mouse_pos[0] <= space4+icon_set) and (390 < mouse_pos[1] <= 495): # row 4
                        win.blit(game_info[i][4], (space4*add_value, icon_set*5))
                        code = i
                    else:
                        win.blit(game_info[i][3], (space4*add_value, icon_set*5))
                    space4+=icon_set
                else:
                    if (space <= mouse_pos[0] <= space+icon_set) and (65 <= mouse_pos[1] <= 150): # row 0
                        win.blit(game_info[i][4], (space*add_value, icon_set))
                        code = i
                    else:
                        win.blit(game_info[i][3], (space*add_value, icon_set))
                space+=80
        else:
            if loc[0][0] != 285:
                loc[0][0]+=0.5
                win.blit(font.render("There are no games there", True, whycolor), (loc[0][0], loc[0][1]))
            elif loc[0][1] != 450:
                loc[0][1]+=0.5
                win.blit(font.render("There are no games there", True, whycolor), (loc[0][0], loc[0][1]))
            elif loc[1][0] != 5:
                loc[1][0]-=0.5
                win.blit(font.render("There are no games there", True, whycolor), (loc[1][0], loc[1][1]))
            elif loc[1][1] != 65:
                loc[1][1]-=0.5
                win.blit(font.render("There are no games there", True, whycolor), (loc[1][0], loc[1][1]))
            else:
                loc = [[5, 65], [285, 450]]

    if add:
        if keys[pygame.K_END]:
            add = False
            main = True
            new = main_color
        # text on screen
        win.blit(font.render("Enter the path of the game's executable file.", True, BLACK), (50, 50))
        win.blit(font.render(info_text, True, selected_color), (50, HEIGHT-100))
        if 450 <= mouse_pos[1]: # Exit
            win.blit(font.render("Press 'END' Button or click here.", True, RED), (140, 450))
        else:
            win.blit(font.render("Press 'END' Button or click here.", True, YELLOW), (140, 450))
        # INPUT BOX
        pygame.draw.rect(win, color, input_box, 5)
        txt_surface = font.render(text, True, color)
        win.blit(txt_surface, (input_box.x + 5, input_box.y + 5))
        input_box.w = max(200, txt_surface.get_width()+10)
        # ICON
        if ex_file == 2:
            win.blit(pygame.transform.scale(file_explorer, (128, 128)), (50, 250))
        else:
            if ((50 <= mouse_pos[0] <= 180) and (250 <= mouse_pos[1] <= 370)): # File Explorer
                win.blit(pygame.transform.scale(file_explorer, (100, 100)), (50+16, 250+16))
            else:
                win.blit(file_explorer, (50, 250))

        if ((340 <= mouse_pos[0] <= 460) and (250 <= mouse_pos[1] <= 370)): # Add Game
            win.blit(pygame.transform.scale(add_game, (100, 100)), (340+16, 250+16))
        else:
            # win.blit(pygame.transform.scale(trash, (64, 64)), (250, 250))
            win.blit(add_game, (340, 250))

        if ((620 <= mouse_pos[0] <= 720) and (250 <= mouse_pos[1] <= 370)): # trash -_-
            win.blit(pygame.transform.scale(trash, (100, 100)), (600+16, 250+16))
        else:
            # win.blit(pygame.transform.scale(trash, (61, 61)), (250, 250))
            win.blit(trash, (600, 250))

        match ex_file:
            case 1: win.blit(question, (30, 100))
            case 2: win.blit(check, (30, 100))
            case 3: win.blit(Xno, (30, 100))

    if cmd:
        input_box = pygame.Rect(100, 110, 600, 48)
        pygame.draw.rect(win, color, input_box, 5)
        txt_surface = font.render(text, True, color)
        win.blit(txt_surface, (input_box.x + 5, input_box.y + 5))
        # input_box.w = max(200, txt_surface.get_width()+10)

        win.blit(font.render(info_text, True, selected_color), (50, HEIGHT-100))
        win.blit(font.render("-> Command Line (CMD)", True, WHITE), (50, 50))
        win.blit(CHcmd, (30, 100))

        if 450 <= mouse_pos[1]: # Exit
            win.blit(font.render("Press 'END' Button or click here.", True, RED), (140, 450))
        else:
            win.blit(font.render("Press 'END' Button or click here.", True, YELLOW), (140, 450))

        if ((110 <= mouse_pos[0] <= 240) and (190 <= mouse_pos[1] <= 320)): # Left -> chk bx
            win.blit(pygame.transform.scale(Rcmd, (100, 100)), (120, 200))
            # win.blit(Rcmd, (100, 180))
        else:
            win.blit(Rcmd, (100, 180))
            
        if ((330 <= mouse_pos[0] <= 470) and (190 <= mouse_pos[1] <= 320)): # Center -> CMD
            win.blit(pygame.transform.scale(Mcmd, (100, 100)), (WIDTH/2-50, 200))
        else:
            win.blit(Mcmd, (WIDTH/2-75, 180))

        if ((585 <= mouse_pos[0] <= 680) and (190 <= mouse_pos[1] <= 320)): # Right -> Trash
            win.blit(pygame.transform.scale(Tcmd, (100, 100)), (580, 200))
            # win.blit(Tcmd, (560, 180))
        else:
            win.blit(Tcmd, (560, 180))

    if change_name:
        input_box = pygame.Rect(100, 150, 600, 48)
        pygame.draw.rect(win, color, input_box, 5)
        txt_surface = font.render(text, True, color)
        win.blit(txt_surface, (input_box.x + 5, input_box.y + 5))
        win.blit(CHcmd, (30, 140))
        win.blit(font.render("Rename (Your Name)", True, WHITE), (50, 50))
        win.blit(font.render("Type the new name :", True, WHITE), (100, 100))
        win.blit(font.render(info_text, True, selected_color), (50, 400))
        if ((210 <= mouse_pos[0] <= 340) and (210 <= mouse_pos[1] <= 335)): # SBT
            win.blit(pygame.transform.scale(Rcmd, (100, 100)), (225, 225))
        else:
            win.blit(Rcmd, (200, 200))
        if ((460 <= mouse_pos[0] <= 590) and (210 <= mouse_pos[1] <= 335)): # DLT
            win.blit(pygame.transform.scale(trash, (100, 100)), (475, 225))
        else:
            win.blit(trash, (450, 210))
        if 450 <= mouse_pos[1]: # Exit
            win.blit(font.render("Press 'END' Button or click here.", True, RED), (140, 450))
        else:
            win.blit(font.render("Press 'END' Button or click here.", True, YELLOW), (140, 450))

    if rename_name:
        input_box = pygame.Rect(100, 150, 600, 48)
        pygame.draw.rect(win, color, input_box, 5)
        txt_surface = font.render(text, True, color)
        win.blit(txt_surface, (input_box.x + 5, input_box.y + 5))
        win.blit(CHcmd, (30, 140))
        win.blit(font.render("Rename (G Name)", True, WHITE), (50, 50))
        win.blit(font.render("Type the new name :", True, WHITE), (100, 100))
        win.blit(font.render(info_text, True, selected_color), (50, 400))
        if ((210 <= mouse_pos[0] <= 340) and (210 <= mouse_pos[1] <= 335)): # SUBM
            win.blit(pygame.transform.scale(Rcmd, (100, 100)), (225, 225))
        else:
            win.blit(Rcmd, (200, 200))
        if ((460 <= mouse_pos[0] <= 590) and (210 <= mouse_pos[1] <= 335)): # TRSH
            win.blit(pygame.transform.scale(trash, (100, 100)), (475, 225))
        else:
            win.blit(trash, (450, 210))
        if 450 <= mouse_pos[1]: # Exit
            win.blit(font.render("Press 'END' Button or click here.", True, RED), (140, 450))
        else:
            win.blit(font.render("Press 'END' Button or click here.", True, YELLOW), (140, 450))

    if change_icon_tf:
        selected_color = (255-background_color[0], 255-background_color[1], 255-background_color[2])
        win.blit(font.render("Change Icon", True, selected_color), (50, 50))
        win.blit(font.render(info_text, True, GREEN), (50, 400))
        win.blit(your_picture[0], (100, 234)) # Old Picture
        win.blit(your_picture[1], (300, 234)) # New Picture
        pygame.draw.rect(win, selected_color, (60, 222, 400, 150), 5)
        if (555 <= mouse_pos[0] <= 670) and (240 <= mouse_pos[1] <= 355): # S B M T
            win.blit(pygame.transform.scale(submit, (100, 100)), (565, 250))
        else:
            win.blit(submit, (550, 234))
        if ((60 <= mouse_pos[0] <= 380) and (130 <= mouse_pos[1] <= 160)) or ((512 <= mouse_pos[0] <= 690) and (45 <= mouse_pos[1] <= 185)):
            win.blit(font.render("Open File Manager", True, GREEN), (60, 130))
            win.blit(pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (150, 150)), (525, 35))
        else:
            win.blit(font.render("Open File Manager", True, selected_color), (60, 130))
            win.blit(pygame.transform.scale(pygame.image.load(f"{main_path}file-explorer-100.png"), (200, 200)), (500, 10))

        if 450 <= mouse_pos[1]: # Exit
            win.blit(font.render("Press 'END' Button or click here.", True, RED), (140, 450))
        else:
            win.blit(font.render("Press 'END' Button or click here.", True, YELLOW), (140, 450))

    if details_left:
        if check_tf:
            path = str(Path(game_info[code][1]).parent)
            total_size = 0
            if len(path) <= 4:
                total_size = os.path.getsize(game_info[code][1])
            else:
                for dirpath, dirnames, filenames in os.walk(path):
                    for filename in filenames:
                        file_path = os.path.join(dirpath, filename)
                        if os.path.isfile(file_path):
                            total_size += os.path.getsize(file_path)
                # kb = total_size / 1024
                # mb = kb / 1024
                # gb = mb / 1024
                total_size = (total_size / 1024) / 1024
            # print(f"Total: {total_size}\nMB: {mb}\nGB: {gb}")
            check_tf = False
        if ((550 <= mouse_pos[0] <= 760) and (20 <= mouse_pos[1] <= 40)): # Delete Game
            win.blit(fontL.render("Delete This Game", True, RED), (WIDTH/2+150, 20))
        else:
            win.blit(fontL.render("Delete This Game", True, WHITE), (WIDTH/2+150, 20))
        win.blit(font.render("Game Information", True, WHITE), (20, 20))
        win.blit(game_info[code][3], (WIDTH/2-32, 20)) # AX
        win.blit(font.render(f"Name: {game_info[code][2]}", True, WHITE), (50, 100))
        win.blit(font.render(f"Size: {int(total_size)} MB", True, WHITE), (50, 150))
        win.blit(font.render("Path: ", True, WHITE), (50, 200))
        win.blit(fontL.render(f"    {game_info[code][1]}", True, WHITE), (50, 250))
        win.blit(font.render(f"Code in app: {code}", True, WHITE), (50, 300))
        win.blit(font.render(f"Code in db: {game_info[code][0]}", True, WHITE), (50, 350))
        
        if 450 <= mouse_pos[1]: # Exit
            win.blit(font.render("Press 'END' Button or click here.", True, RED), (140, 450))
        else:
            win.blit(font.render("Press 'END' Button or click here.", True, YELLOW), (140, 450))

    if details_right:
        selected_color = (255-background_color[0], 255-background_color[1], 255-background_color[2])
        #icon
        win.blit(change_icon, (10, 0))
        win.blit(rename, (280, 0))
        win.blit(open_file_location, (470, 0))
        # text
        win.blit(font.render(info_text, True, selected_color), (50, 400))
        if (25 <= mouse_pos[1] <= 45):
            if (75 <= mouse_pos[0] <= 230): # Change icon
                win.blit(fontL.render("Change Icon", True, GREEN), (75, 25))
            else:
                win.blit(fontL.render("Change Icon", True, WHITE), (75, 25))
            if (350 <= mouse_pos[0] <= 450): # Rename
                win.blit(fontL.render("Rename", True, GREEN), (350, 25))
            else:
                win.blit(fontL.render("Rename", True, WHITE), (350, 25))
            if (540 <= mouse_pos[0] <= 765): # open file location
                win.blit(fontL.render("Open File Location", True, GREEN), (540, 25))
            else:
                win.blit(fontL.render("Open File Location", True, WHITE), (540, 25))
        else:
            win.blit(fontL.render("Open File Location", True, WHITE), (540, 25))
            win.blit(fontL.render("Rename", True, WHITE), (350, 25))
            win.blit(fontL.render("Change Icon", True, WHITE), (75, 25))

        pygame.draw.rect(win, BLACK, (0, 0, WIDTH, 65), 5) # Main Menu
        # pygame.draw.rect(win, BLACK, (0, 0, WIDTH, HEIGHT), 5) # BOX -_-

        # MAIN MENU
        space = 10
        space1 = 10
        space2 = 10
        space3 = 10
        space4 = 10
        count = 0
        for i in range(num_games): # max -> 8
            count+=1
            if 10 < count <= 20:
                if (space1 <= mouse_pos[0] <= space1+icon_set) and (150 < mouse_pos[1] <= 230): # row 1
                    win.blit(game_info[i][4], (space1*add_value, icon_set*2))
                    code = i
                else:
                    win.blit(game_info[i][3], (space1*add_value, icon_set*2))
                space1+=icon_set
            elif 20 < count <= 30:
                if (space2 <= mouse_pos[0] <= space2+icon_set) and (230 < mouse_pos[1] <= 300): # row 2
                    win.blit(game_info[i][4], (space2*add_value, icon_set*3))
                    code = i
                else:
                    win.blit(game_info[i][3], (space2*add_value, icon_set*3))
                space2+=icon_set
            elif 30 < count <= 40:
                if (space3 <= mouse_pos[0] <= space3+icon_set) and (300 < mouse_pos[1] <= 390): # row 3
                    win.blit(game_info[i][4], (space3*add_value, icon_set*4))
                    code = i
                else:
                    win.blit(game_info[i][3], (space3*add_value, icon_set*4))
                space3+=icon_set
            elif 40 <= count:
                if (space4 <= mouse_pos[0] <= space4+icon_set) and (390 < mouse_pos[1] <= 495): # row 4
                    win.blit(game_info[i][4], (space4*add_value, icon_set*5))
                    code = i
                else:
                    win.blit(game_info[i][3], (space4*add_value, icon_set*5))
                space4+=icon_set
            else:
                if (space <= mouse_pos[0] <= space+icon_set) and (65 <= mouse_pos[1] <= 150): # row 0
                    win.blit(game_info[i][4], (space*add_value, icon_set))
                    code = i
                else:
                    win.blit(game_info[i][3], (space*add_value, icon_set))
            space+=80

        if 450 <= mouse_pos[1]: # Exit
            win.blit(font.render("Press 'END' Button or click here.", True, RED), (140, 450))
        else:
            win.blit(font.render("Press 'END' Button or click here.", True, YELLOW), (140, 450))
    else:
        pygame.draw.rect(win, WHITE, (0, 0, WIDTH, HEIGHT), 5) # BOX -_-

    if me_mouse_pos:
        print(mouse_pos)
    if mjen[2]:
        win.blit(dirty, (0, 0))

    # pygame.draw.rect(win, WHITE, (0, 0, WIDTH, HEIGHT), 5) # BOX -_-
    pygame.display.update()

"""
    -> 14.1703122545
    >>> THIS PROGRAM IS NOT OPTIMIZED AT ALL ...
    >>> PLEASE OPTIMIZE IT -_-
    >>> "M.J.E.N"
"""
