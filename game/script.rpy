label start:
    scene black
    with None

    play music "assets/soundtracks/soundtrack_menu.ogg" fadein 2.0

    # Intro Title
    show text "{size=80}EDVENTURE{/size}" with Dissolve(2.0)
    pause 2.0
    hide text with Dissolve(1.5)

    pause 0.5

    # Chapter Title
    show text "{size=50}Chapitre 1 : L'Initialisation{/size}" with Dissolve(2.0)
    pause 2.0
    hide text with Dissolve(1.5)

    pause 0.5

    # Ask for player name
    python:
        name_input = renpy.input("Comment t'appelles-tu ?", length=32)
        name_input = name_input.strip()
        
        if name_input:
            player_name = name_input
        else:
            player_name = "Alex" # Nom par défaut

    jump ch1_scene_1
