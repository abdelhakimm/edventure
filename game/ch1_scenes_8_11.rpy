label ch1_scene_8:

    # Scène 8
    $ _preferences.voice_sustain = True
    # Background sans radio ni PC, on les affiche séparément
    scene bg room_night_v02 with fade
    show pc_chambre_static:
        xalign 0.10
        yalign 0.55
        zoom 1.0
    show radio_static:
        xalign 0.55
        yalign 0.45
        zoom 1.0

    # Son/musique de fond un peu lourde/déprimée
    play music "assets/soundtracks/soundtrack_introspection.ogg" fadein 0.5 volume 0.3 
    $ renpy.pause(3.0, hard=True)
    # L’étudiant, pensif
    voice "assets/voices/player_male/chapitre_1/player_m_16.ogg"
    $ Preference("auto-forward", "enable")()
    n "(Enfin à la maison… Qu’est-ce que je fais là ? Cette formation… est-ce que c’est ce que je veux vraiment ?)"
    $ Preference("auto-forward", "disable")()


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
            $ ch1_radio_click_count = 1
            $ ch1_radio_done = True
            
            # Jouer l'animation radio
            show radio_allumee_anim at radio_position
            
            if ch1_radio_click_count == 1:
                # File 1 found: À quoi sert vraiment l_exigenceV3.mp3
                play music "assets/soundtracks/soundtrack_radio-1-new.ogg" noloop 
              
                
                # Afficher les paroles en italique dans la boîte de dialogue
                "{cps=0}{i}Tu veux un corps stylé ?
                Rouler en GT ?
                Maison de rêve, vue sur la baie, que le monde soit à tes pieds ?
                Tu ferais mieux d'bosser,
                Va bosser, bosser, bosser, bosser…{/i}{/cps}{w=21.0}{nw}"
                $ Preference("auto-forward", "enable")()
                voice "assets/voices/player_male/chapitre_1/player_m_17.ogg"
                n "(On ne parle que de ça… Etudier, travailler, être productif, réussir… Est-ce que c’est ça, l’objectif d’une vie ?){nw}"
                $ Preference("auto-forward", "disable")()
            hide radio_allumee_anim
            play music "assets/soundtracks/soundtrack_introspection.ogg" fadein 1.0 volume 0.3


        elif _return == "pc":
            $ ch1_netflix_done = True
            # Remplacer veille par Zedflix
            show pc_zedflix_anim at pc_chambre_position
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/a_voice/a_voice_1.ogg"
            v "Ah bah bravo ! Parce qu’en plus de ton futur diplôme sponsorisé par Chat GPT, tu comptes mater des séries à longueur de temps ?{nw}"
            voice "assets/voices/player_male/chapitre_1/player_m_18.ogg"
            n "Hein ? Qui… qui parle ? (Je deviens fou moi...){nw}"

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
    # L'étudiant, pensif [soundtrack_lullaby.ogg]
    play music "assets/soundtracks/soundtrack_lullaby.ogg" fadein 1.0 volume 0.25
    voice "assets/voices/player_male/chapitre_1/player_m_19.ogg"
    $ Preference("auto-forward", "enable")()
    n "(Bon, il est temps de dormir, on verra ça demain…)"
    $ Preference("auto-forward", "disable")()
    $ renpy.pause(1.0, hard=True)

    # Lancer la fermeture des yeux ET la voix EN MÊME TEMPS
    show eyes_closing_anim_slow at eyelid_overlay
    voice "assets/voices/a_voice/a_voice_3.ogg"
    $ Preference("auto-forward", "enable")()
    v "Dodo, l'enfant do, l'enfant dormira bientôt…"
    $ Preference("auto-forward", "disable")()

    # Attendre que les yeux soient complètement fermés
    $ renpy.pause(2.0, hard=True)

    # Scène 11
    # Menu de parcours - écran noir
    stop music fadeout 1.5
    scene black with Fade(0.5, 0.5, 0.5)
    play music "assets/soundtracks/soundtrack_menu.ogg" volume 0.5

    call screen ch1_path_menu
    $ choix_chapitre = _return
    
    # Lancement du pré-chargement pour préparer le terrain au chapitre 2
    if choix_chapitre in ["ch2_alg_init", "ch2_scene_bagdad"]:
        $ renpy.start_predict("assets/characters/doc/*.webp")
        $ renpy.start_predict("assets/characters/pere/*.webp")
        $ renpy.start_predict("assets/characters/soeur/*.webp")
        
    call exec_preloader

    $ _preferences.voice_sustain = False
    
    if choix_chapitre == "ch2_alg_init":
        jump ch2_alg_init
    elif choix_chapitre == "ch2_scene_bagdad":
        jump ch2_scene_bagdad
    else:
        jump ch2_entre_init
    return


# Defining script-local screen if not in screens.rpy
screen ch1_room_clicks_interaction():
    modal True
    # Radio
    imagebutton:
        idle "ui_radio_icon"
        hover "ui_radio_icon_hover"
        xpos 400 ypos 600
        action Return("radio")

    # PC
    imagebutton:
        idle "ui_pc_icon"
        hover "ui_pc_icon_hover"
        xpos 1000 ypos 600
        action Return("pc")
        
    if ch1_radio_done and ch1_netflix_done:
        textbutton "Dormir" action Return("finish") xpos 1500 ypos 900

# Update loop to support 'finish'
# label .interact_loop_v2:
#     call screen ch1_room_clicks_interaction
     
#     if _return == "finish":
#         jump .after_interactions
     
#     elif _return == "radio":
#         $ ch1_radio_click_count += 1
#         $ ch1_radio_done = True
#         if ch1_radio_click_count == 1:
#             play music "assets/soundtracks/radio/À quoi sert vraiment l_exigenceV3.mp3"
#             n "(On ne parle que de ça… Etudier, travailler, être productif, réussir… Est-ce que c’est ça, l’objectif d’une vie ?)"
#         else:
#             play music "assets/soundtracks/radio/Tu veux un corps stylé _v3.mp3"
#             n "(Encore une chanson sur le travail ? Ouais… La vie, ce n’est pas que bosser… Peut-être que j’avais besoin d’entendre ça maintenant.)"
             
#     elif _return == "pc":
#         $ ch1_netflix_done = True
#         voice "assets/voices/a_voice/a_voice_2.ogg"
#         v "Ah bah bravo ! Parce qu’en plus de ton diplôme sponsorisé par Chat GPT, tu comptes binge-watcher sans conséquence ?"
#         n "Encore cette voix ?!"
         
#     jump .interact_loop_v2
         
screen ch1_path_menu():
    tag menu
    modal True

    add "bgMenu"

    frame:
        background None
        align (0.5, 0.5)
        padding (32, 24)
        vbox:
            spacing 18
            text "Choisissez votre parcours" size 42 xalign 0.5 outlines [(2, "#000000", 0, 0)]

            textbutton "Développer une entreprise à l’ère de l'IA":
                xalign 0.5
                text_color "#ffffff"
                text_hover_color "#F9A31A"
                text_size 26
                text_outlines [(2, "#000000", 0, 0)]
                action Return("ch2_alg_init")

            textbutton "Initiation à l’algorithmique":
                xalign 0.5
                text_color "#888888"
                text_hover_color "#F9A31A"
                text_outlines [(2, "#000000", 0, 0)]
                action None

            textbutton "Initiation à l’entrepreneuriat":
                xalign 0.5
                text_color "#888888"
                text_hover_color "#F9A31A"
                text_outlines [(2, "#000000", 0, 0)]
                action None

            textbutton "Initiation à la comptabilité":
                xalign 0.5
                text_color "#888888"
                text_hover_color "#F9A31A"
                text_outlines [(2, "#000000", 0, 0)]
                action None

            textbutton "Initiation à la finance":
                xalign 0.5
                text_color "#888888"
                text_hover_color "#F9A31A"
                text_outlines [(2, "#000000", 0, 0)]
                action None

