## Label de démarrage (demande de prénom, etc.)
label start:
    scene bgMenu
    
    # 1. Pop-up Safari
    call screen popup_safari

    # 2. Pop-up À propos des options
    call screen popup_options

    # Ask for player name
    python:
        name_input = renpy.input("Comment t'appelles-tu ?", length=32)
        name_input = name_input.strip()
        
        if name_input:
            player_name = name_input
        else:
            player_name = "Alex" # Nom par défaut

    # Ask for player gender
    show screen fullscreen_hint
    show screen gender_prompt
    menu:
        "Un homme":
            $ player_gender = "m"

        "Une femme":
            $ player_gender = "f"

    hide screen gender_prompt
    hide screen fullscreen_hint

    # DEBUG : Choix du chapitre (à retirer en production)
    menu:
        "Par quel chapitre commencer ?"
        
        "Chapitre 1":
            call exec_preloader
            jump ch1_scene_1
        
        "Chapitre 2 (debug)":
            call exec_preloader
            jump ch2_alg_init

        "Mi-Chapitre 2 (debug)":
            call exec_preloader
            jump ch2_scene_bagdad

        "Chapitre 3 (debug)":
            call exec_preloader
            jump ch3_scene_1


