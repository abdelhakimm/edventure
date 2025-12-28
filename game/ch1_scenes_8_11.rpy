label ch1_scene_8:

    # Scène 8
    # Background: background_room_night.png
    scene bg room_night with fade

    # Son/musique de fond un peu lourde/déprimée
    play music "assets/soundtracks/sound_effects/empty_flat.ogg" fadein 0.5 

    # L’étudiant, pensif
    n "(Enfin à la maison… Qu’est-ce que je fais là ? Cette formation… est-ce que c’est ce que je veux vraiment ?)"

    # Une voix
    voice "assets/voices/a_voice/a_voice_1.ogg"
    v "Haha, t’inquiète, comme tous les diplômes, le tien sera aussi sponsorisé par ChatGPT ! Et puis, ton métier consistera à envoyer des emails à longueur de journée !"

    # L’étudiant, pensif
    n "(Hein ? Qui… Qui parle ? Non… C’est sûrement le fruit de mon imagination…)"

    # Scène 9
    # Choix 1 : Radio. Choix 2 : Netflix (PC)
    # Deux actions à réaliser.

    $ ch1_radio_click_count = 0
    $ ch1_radio_done = False
    $ ch1_netflix_done = False

    label .interact_loop:
        if ch1_radio_done and ch1_netflix_done:
            jump .after_interactions

        call screen ch1_room_clicks

        if _return == "radio":
            $ ch1_radio_click_count += 1
            $ ch1_radio_done = True
            
            # Jouer l'animation radio
            show radio_allumee_anim at radio_position
            
            if ch1_radio_click_count == 1:
                # File 1 found: À quoi sert vraiment l_exigenceV3.mp3
                play music "assets/soundtracks/radio/À quoi sert vraiment l_exigenceV3.mp3"
                n "(On ne parle que de ça… Etudier, travailler, être productif, réussir… Est-ce que c’est ça, l’objectif d’une vie ?)"
            else:
                # File 2 found: Tu veux un corps stylé _v3.mp3
                play music "assets/soundtracks/radio/Tu veux un corps stylé _v3.mp3"
                n "(Encore une chanson sur le travail ? Ouais… La vie, ce n’est pas que bosser… Peut-être que j’avais besoin d’entendre ça maintenant.)"
            
            pause 6.0
            hide radio_allumee_anim

        elif _return == "pc":
            $ ch1_netflix_done = True
            stop music fadeout 0.5
            # Remplacer veille par Zedflix
            show pc_zedflix_anim at pc_chambre_position
            voice "assets/voices/a_voice/a_voice_2.ogg"
            v "Ah bah bravo ! Parce qu’en plus de ton diplôme sponsorisé par Chat GPT, tu comptes binge-watcher sans conséquence ?"
            
            n "Encore cette voix ?!"
            
            pause 6.0
            hide pc_zedflix_anim
        
        elif _return == "done":
            jump .after_interactions

        jump .interact_loop

    label .after_interactions:

    # Scène 10
    # [Effet fondu]
    stop music fadeout 1.0 # Stop radio/empty_flat
    
    
    # => [Effet fermer les paupières]
    show eyelids at close_eyes
    pause 2.0
    
    # Vue subjective du plafond (l'étudiant.e est sur son lit)
    scene bg plafond_zoom with Fade(1.0, 0.5, 1.0)
    pause 2.0
    # L’étudiant, pensif [soundtrack_lullaby.ogg]
    play music "assets/soundtracks/soundtrack_lullaby.ogg" fadein 1.0

    n "(Bon, il est temps de dormir, on verra ça demain…)"

    voice "assets/voices/a_voice/a_voice_3.ogg"
    v "Dodo, l'enfant do, l'enfant dormira bientôt…"

    # Scène 11
    # Menu de parcours
    stop music fadeout 0.5
    play music "assets/soundtracks/soundtrack_menu.ogg"

    call screen ch1_path_menu

    return

# Defining script-local screen if not in screens.rpy
screen ch1_room_clicks_interaction():
    modal True
    # Radio
    imagebutton:
        idle "assets/ui/radio_icon.png" # Missing asset
        hover "assets/ui/radio_icon_hover.png"
        xpos 400 ypos 600
        action Return("radio")

    # PC
    imagebutton:
        idle "assets/ui/pc_icon.png" # Missing asset
        hover "assets/ui/pc_icon_hover.png"
        xpos 1000 ypos 600
        action Return("pc")
        
    if ch1_radio_done and ch1_netflix_done:
        textbutton "Dormir" action Return("finish") xpos 1500 ypos 900

# Update loop to support 'finish'
label .interact_loop_v2:
    call screen ch1_room_clicks_interaction
     
    if _return == "finish":
        jump .after_interactions
     
    elif _return == "radio":
        $ ch1_radio_click_count += 1
        $ ch1_radio_done = True
        if ch1_radio_click_count == 1:
            play music "assets/soundtracks/radio/À quoi sert vraiment l_exigenceV3.mp3"
            n "(On ne parle que de ça… Etudier, travailler, être productif, réussir… Est-ce que c’est ça, l’objectif d’une vie ?)"
        else:
            play music "assets/soundtracks/radio/Tu veux un corps stylé _v3.mp3"
            n "(Encore une chanson sur le travail ? Ouais… La vie, ce n’est pas que bosser… Peut-être que j’avais besoin d’entendre ça maintenant.)"
             
    elif _return == "pc":
        $ ch1_netflix_done = True
        voice "assets/voices/a_voice/a_voice_2.ogg"
        v "Ah bah bravo ! Parce qu’en plus de ton diplôme sponsorisé par Chat GPT, tu comptes binge-watcher sans conséquence ?"
        n "Encore cette voix ?!"
         
    jump .interact_loop_v2
         
screen ch1_path_menu():
    tag menu
    modal True

    frame:
        align (0.5, 0.5)
        padding (32, 24)
        vbox:
            spacing 18
            text "Choisissez votre parcours" size 42 xalign 0.5

            textbutton "Initiation à l'algorithmique":
                xalign 0.5
                action Jump("ch2_alg_init")

            textbutton "Initiation à l’entrepreneuriat":
                xalign 0.5
                action Jump("ch2_entre_init")
