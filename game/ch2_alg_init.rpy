label ch2_alg_init:

    # Scène 1 - Scène de l’ordinateur (rêve)
    # Illustration : Ordinateur Hello, World
    # Musique : soundtrack_dream_compressed.ogg (Using soundtrack_dream.ogg as per plan)
    
    # Définition de l'animation de clignotement
    transform blinking_dot:
        alpha 0.0
        linear 1.0 alpha 1.0
        linear 1.0 alpha 0.0
        repeat

    # Effet de vibration rapide pour le voyage dans le temps
    transform timetravel_shake:
        xalign 0.5 yalign 0.5
        choice:
            linear 0.02 xoffset 8 yoffset 8
        choice:
            linear 0.02 xoffset -8 yoffset -8
        choice:
            linear 0.02 xoffset 8 yoffset -8
        choice:
            linear 0.02 xoffset -8 yoffset 8
        repeat
        
    transform timetravel_shake_2s:
        choice:
            linear 0.02 xoffset 8 yoffset 8
        choice:
            linear 0.02 xoffset -8 yoffset -8
        choice:
            linear 0.02 xoffset 8 yoffset -8
        choice:
            linear 0.02 xoffset -8 yoffset 8
        repeat 100
        linear 0.02 xoffset 0 yoffset 0

    # Animation: Ouverture progressive des yeux (ATL)
    image eyes_opening_anim:
        "assets/backgrounds/blink_05_closed.webp"
        pause 0.2
        "assets/backgrounds/blink_04.webp" with Dissolve(0.2)
        pause 0.2
        "assets/backgrounds/blink_03.webp" with Dissolve(0.2)
        pause 0.2
        "assets/backgrounds/blink_02.webp" with Dissolve(0.2)
        pause 0.2
        "assets/backgrounds/blink_01.webp" with Dissolve(0.2)
        pause 0.2

    scene expression "assets/Chapitre 02/PC_dream/computer_hello_a .webp" as bg_computer_hello with Fade(1.0, 0.0, 1.0)
    
    # Afficher le point qui clignote par dessus
    show expression "assets/Chapitre 02/PC_dream/computer_hello_b.webp" at blinking_dot
    
    # Activer voice sustain pour apparition auto (comme ch1)
    $ _preferences.voice_sustain = True

    play music "assets/soundtracks/soundtrack_dream.ogg" fadein 2.0 volume 0.5
    
    # Préchargement des sprites de personnages pour ce chapitre
    $ renpy.start_predict("assets/characters/doc/*.webp")
    $ renpy.start_predict("assets/characters/pere/*.webp")
    $ renpy.start_predict("assets/characters/soeur/*.webp")
    
    # Préchargement anticipé des animations lourdes (machine + lait)
    # pour éviter le pixellisé au moment de leur affichage
    $ renpy.start_predict("assets/Chapitre 02/time_machine/time_machine_loop/*.webp")
    $ renpy.start_predict("assets/Chapitre 02/time_machine/time_machine_activate/*.webp")
    $ renpy.start_predict("assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/*.webp")
    $ renpy.start_predict("assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/*.webp")
    $ renpy.start_predict("assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/*.webp")
    $ renpy.start_predict("assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/*.webp")
    $ renpy.start_predict("assets/Chapitre 02/doc_speaks_with_remote_control/doc_speaks_with_remote_control/*.webp")
    $ renpy.start_predict("doc animation remote")
    
    # --- DEFINITION IMAGE DOC ---
    image doc neutre1 = "assets/characters/doc/doc_neutre1.webp"
    image doc neutre2 = "assets/characters/doc/doc_neutre2.webp"
    image doc neutre3 = "assets/characters/doc/doc_neutre3.webp"

    image doc amuse1 = "assets/characters/doc/doc_amuse1.webp"
    image doc amuse2 = "assets/characters/doc/doc_amuse2.webp"
    image doc amuse3 = "assets/characters/doc/doc_amuse3.webp"

    # Animation de parole (lip-sync) pour Doc
    image doc talk = DynamicDisplayable(
        lambda st, at: (
            ["assets/characters/doc/doc_neutre1.webp",
            "assets/characters/doc/doc_neutre2.webp",
            "assets/characters/doc/doc_neutre3.webp"][int(st / 0.12) % 3],
            0.12
        ) if renpy.sound.is_playing(channel="voice") else (
            "assets/characters/doc/doc_neutre1.webp",
            0.1
        )
    )

    # Animation de parole (lip-sync) pour Doc avec télécommande dans le téléphone
    image doc talk remote = DynamicDisplayable(
        lambda st, at: (
            ["assets/Chapitre 02/doc_speaks_with_remote_control/doc_speaks_with_remote_control/doc_remote_speak1.webp",
             "assets/Chapitre 02/doc_speaks_with_remote_control/doc_speaks_with_remote_control/doc_remote_speak2.webp",
             "assets/Chapitre 02/doc_speaks_with_remote_control/doc_speaks_with_remote_control/doc_remote_speak3.webp"][int(st / 0.12) % 3],
            0.12
        ) if renpy.sound.is_playing(channel="voice") else (
            "assets/Chapitre 02/doc_speaks_with_remote_control/doc_speaks_with_remote_control/doc_remote_speak1.webp",
            0.1
        )
    )

    # Image de la télécommande en pause (première frame)
    image doc remote idle = "assets/Chapitre 02/doc_speaks_with_remote_control/doc_speaks_with_remote_control/doc_remote_speak1.webp"
    image doc remote idle bagdad = "assets/Chapitre 02/doc_speaks_with_remote_control/doc_speaks_with_remote_control/doc_remote_speak3.webp"

    # Animation d'activation de la télécommande par Doc (16 images ATL)
    image doc animation remote:
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0001.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0002.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0003.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0004.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0005.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0006.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0007.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0008.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0009.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0010.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0011.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0012.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0013.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0014.webp"
        0.08
        "assets/Chapitre 02/doc_animation_remote_control/doc_animation_remote_control/Doc_Anim_0015.webp"
        0.08

    image doc animation remote bagdad:
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_01.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_02.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_03.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_04.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_05.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_06.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_07.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_08.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_09.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_10.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_11.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_12.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_13.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_14.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_15.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_16.webp"
        0.08
        "assets/Chapitre 02/doc_animation_screensize_remote_control/Doc_anim_screensize_17.webp"
        0.08

    # Animation de parole Amusé
    image doc amuse talk = DynamicDisplayable(
        lambda st, at: (
            ["assets/characters/doc/doc_amuse1.webp",
            "assets/characters/doc/doc_amuse2.webp",
            "assets/characters/doc/doc_amuse3.webp"][int(st / 0.12) % 3],
            0.12
        ) if renpy.sound.is_playing(channel="voice") else (
            "assets/characters/doc/doc_amuse1.webp",
            0.1
        )
    )

    image doc amuse = "assets/characters/doc/doc_amuse1.webp"
    image doc neutral = "assets/characters/doc/doc_neutre1.webp"

    image doc = "assets/characters/doc/doc_neutre1.webp"

    # Position Doc à droite
    transform doc_right:
        xalign 0.95
        yalign 1.0
        zoom 0.52

    # Position Doc à gauche
    transform doc_left:
        xalign 0.05
        yalign 1.0
        zoom 0.52

    # Position Doc au centre
    transform doc_center:
        xalign 0.5
        yalign 1.0
        zoom 0.52 # Encore plus petit (-20% supplémentaire)

    # Definition temporaire si pas fait ailleurs (sécurité)
    # AJOUT du callback pour que le lip-sync renpy.sound.is_playing fonctionne bien avec les dialogues
    # Note: stop_talking_callback doit être défini dans init python (ch1_init.rpy le fait déjà)
    define d = Character("Doc", color="#a6a6a6", callback=stop_talking_callback) 
    pause 3.0
    # Doc (doc_chap2_1.ogg) - Amusé/Ravi
    show doc amuse talk at doc_right with moveinright
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_1.ogg"
    d "Alors, tu entends la voix du monde, toi aussi ?{nw}"

    # L’etudiant (player_m_chap2_1.ogg)
    show doc amuse at doc_right # Stop lip-sync
    voice "assets/voices/player_male/chapter_2/player_m_chap2_1.ogg"
    n "Quoi ? Qui êtes-vous ?{nw}"

    # Doc (doc_chap2_2.ogg) - Amusé
    show doc amuse talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_2.ogg"
    d "Je suis Helmet Brain, mais tu peux aussi m'appeler Doc ! Je suis ravi de te rencontrer !{nw}"

    # L’étudiant (player_m_chap2_2.ogg)
    show doc amuse at doc_right
    voice "assets/voices/player_male/chapter_2/player_m_chap2_2.ogg"
    n "“Hello… World” ?{nw}"

    # Doc (doc_chap2_3.ogg) - Neutre/Sérieux
    show doc talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_3.ogg"
    d "“Hello, World”, c’est bien plus qu’une phrase. C’est un rite de passage.{nw}"

    # L’étudiant (player_m_chap2_3.ogg)
    show doc at doc_right
    voice "assets/voices/player_male/chapter_2/player_m_chap2_3.ogg"
    n "Un rite… de passage ?{nw}"

    # Doc (doc_chap2_4.ogg) - Amusé/Enthousiaste
    show doc amuse talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_4.ogg"
    d "Oui, viens avec moi, je vais te montrer !{nw}"

    # ---------------------------------------------------------
    # 2 - Machine à voyager dans le temps
    # Illustration : machine à voyager (MANQUANT - Placeholder)
    # Musique : sound_timemachine_1.ogg + sound_timemachine_2.ogg (MANQUANTS - Placeholder)
    
    stop music fadeout 1.0
    
    # Background : animation time machine en boucle
    scene timemachine_loop_anim with fade
    show doc at doc_right
    
    # Placeholder sounds
    play sound "assets/soundtracks/sound_effects/sound_timemachine_1.ogg" volume 0.3 loop

    
    # L’étudiant (player_m_chap2_4.ogg)
    show doc at doc_right
    voice "assets/voices/player_male/chapter_2/player_m_chap2_4.ogg"
    n "Euh… C’est quoi ce truc ?{nw}"

    # Doc (doc_chap2_5.ogg) - Fier/Amusé
    show doc amuse talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_5.ogg"
    d "Oh, ça ? C’est ma dernière invention, la plus importante de ma vie, le couronnement de toute ma carrière ! On va la tester maintenant !{nw}"

    # L’étudiant (player_m_chap2_5.ogg)
    show doc amuse at doc_right
    voice "assets/voices/player_male/chapter_2/player_m_chap2_5.ogg"
    n "Heu… Vous… vous êtes sûr de vous là ?{nw}"

    # Doc (doc_chap2_6.ogg) - Confiant
    show doc amuse talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_6.ogg"
    d "Absolument ! Encore quelques réglages… et c’est parti !{nw}"

    # [animation électricité + sound_timemachine2 + écran blanc]
    hide doc
    with vpunch
    scene black
    play sound "assets/soundtracks/sound_timemachine_2.ogg"
    $ renpy.movie_cutscene("assets/Chapitre 02/animation_time_machine_silent.webm")

    # La vidéo se termine déjà sur un flash blanc : pas besoin d'un second fondu
    scene expression "#ffffff"
    pause 2.0


    # ---------------------------------------------------------
    # 3 - Scène des informaticiens (rêve)
    # Illustration : Informaticiens Brian Kernighan & Dennis Ritchie
    # Musique : soundtrack_analog_corridor.ogg
    # Sons : son gain objet (à faire - MANQUANT)
    
    scene expression "assets/Chapitre 02/PC_dream/computer_scientists .webp" as bg_scientists with Fade(1.0, 0.0, 1.0)
    
    # Animation lumière clignotante superposée (4 frames)
    image pc_light_anim = Animation(
        "assets/Chapitre 02/PC_dream/VN_chap2_BG02_light-a.webp", 0.30,
        "assets/Chapitre 02/PC_dream/VN_chap2_BG02_light-b.webp", 0.30,
        "assets/Chapitre 02/PC_dream/VN_chap2_BG02_light-c.webp", 0.30,
        "assets/Chapitre 02/PC_dream/VN_chap2_BG02_light-d.webp", 0.30
    )
    show pc_light_anim zorder 1
    pause 3.0
    show doc at doc_right 
    
    play music "assets/soundtracks/soundtrack_analog_corridor.ogg" fadein 2.0 volume 0.5
    queue music "assets/soundtracks/soundtrack_analog_corridor_2.ogg" volume 0.5 loop
    $ renpy.music.set_volume(1.0, channel="voice")
    
    # Doc (doc_chap2_7.ogg) - Explicatif/Neutre
    show doc talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_7.ogg"
    d "Nous sommes arrivés ! Tu vois, tout a commencé dans les années 1970. À l’époque, l’informatique grand public n’existait pas encore. Les ordinateurs étaient énormes, et seuls quelques initiés savaient les utiliser.{nw}"

    # (doc_chap2_8.ogg)
    show doc talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_8.ogg"
    d "Un jour, un informaticien du nom de Brian Kernighan a écrit un manuel pour apprendre un nouveau langage de programmation : le langage C. Ce manuel s’intitulait \"The C Programming Language\", coécrit avec Dennis Ritchie, un autre pionnier de l’informatique.{nw}"

    # (doc_chap2_9.ogg)
    show doc talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_9.ogg"
    d "Et pour montrer le fonctionnement d’un programme simple, Kernighan a choisi d’afficher une phrase très basique, très humaine : \"hello, world\".{nw}"

    # (doc_chap2_10.ogg)
    show doc talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_10.ogg"
    d "Ce n’était pas un hasard. Il aurait pu écrire \"Test 123\", mais non. Il a écrit \"hello, world”, comme si le programme disait bonjour à l’univers.{nw}"

    # (doc_chap2_11.ogg)
    show doc talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_11.ogg"
    d "Et depuis, c’est devenu une tradition dans presque tous les langages. Quand un débutant écrit son tout premier code, il le fait souvent avec cette phrase. C’est le moment où la machine répond, où elle \"parle\" pour la première fois.{nw}"

    # L’étudiant (player_m_chap2_6.ogg)
    show doc at doc_right
    voice "assets/voices/player_male/chapter_2/player_m_chap2_6.ogg"
    n "Donc, c’est une sorte de message de salutation… entre moi et la machine ?{nw}"

    # Doc (doc_chap2_12.ogg)
    show doc talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_12.ogg"
    d "Exactement. Elle te répond. Et à partir de là, tout est possible. Tu peux construire, inventer, comprendre. Mais pour cela, il faut oser écrire ta propre ligne de code. Ta propre histoire.{nw}"

    # L’étudiant (player_m_chap2_7.ogg)
    show doc at doc_right
    voice "assets/voices/player_male/chapter_2/player_m_chap2_7.ogg"
    n "Est-ce que moi aussi, je peux apprendre ?{nw}"

    # Doc (doc_chap2_13.ogg)(avec un sourire ou clin d'œil) - Amusé
    show doc amuse talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_13.ogg"
    d "Tu viens de commencer. Au fait, prends ceci. Tu en auras besoin tout au long de ton aventure.{nw}"

    transform superphone_grow:
        xalign 0.5 yalign 0.5
        zoom 0.0 alpha 0.0
        ease 1.5 zoom 1.0 alpha 1.0

    # Son de réception du superphone
    window hide
    play sound "assets/soundtracks/sound_effects/sound-phone.mp3" volume 0.2
    
    show expression "assets/Chapitre 02/superphone-darkwallpaper.webp" as superphone at superphone_grow zorder 100
    
    show screen notify("Tu reçois le Superphone !")
    pause 7.5
    
    # Doc (doc_chap2_14.ogg) - Neutre
    show doc talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_14.ogg"
    d "Ce superphone gardera une trace de tes progrès et des contenus de ton aventure. Et, avec le temps, de nouvelles fonctionnalités apparaîtront !{nw}"

    # (doc_chap2_15.ogg) - Amical
    show doc amuse talk at doc_right
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_15.ogg"
    d "Il est temps pour moi de repartir. Au plaisir de te revoir pour de nouvelles histoires, à bientôt mon ami.{nw}"

    # Doc repart comme il est venu (par la droite)
    hide doc with moveoutright
    
    # Apparition de l'icône après la conversation
    $ superphone_unlocked = True
    show screen superphone_icon
    
    # Fin de cette scène : Effet disparition de la scène (+musique) pendant 3 secondes
    stop music fadeout 3.0
    scene black with Dissolve(3.0)
    
    # 2 secondes d'écran noir sans musique avant la scène du réveil
    pause 2.0
    
    # --- TRANSITION RÉVEIL ET ANIMATION LEVER ---
    # Musique de la cuisine lancée à faible volume
    play music "assets/soundtracks/soundtrack_morning.ogg" fadein 2.0 volume 0.1
    
    # Affichage du plafond avec effet ouverture des yeux
    scene expression "assets/Chapitre 02/ceiling_daylight-compressed.webp" as bg_ceiling
    show eyes_opening_anim
    pause 1.5
    hide eyes_opening_anim with dissolve
    
    # Réplique vocale du joueur
    voice "assets/voices/player_male/chapter_2/player_m_chap2_7b.ogg"
    n "Wow, c'était quoi ce rêve ?{nw}"
    
    # Préparer le fond de la cuisine sous la vidéo pour un enchaînement direct
    scene bg_kitchen
    
    # Lancement de la musique du lever au démarrage de la vidéo
    play music "assets/Chapitre 02/room_day/soundtrack_getting_up_bed.ogg"
    
    # Passage automatique vers l'animation vidéo du lever
    $ renpy.movie_cutscene("assets/Chapitre 02/animation_getting_up_bed.webm", stop_music=False)
    
    $ _preferences.voice_sustain = False
    jump ch2_scene_4_1
