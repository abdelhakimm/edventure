label ch1_scene_1:

    # Animation d'ouverture avant la première scène de classe
    stop music
    scene black
    play sound "assets/Chapitre 01/sound_game_opening.ogg"
    $ renpy.movie_cutscene("assets/Chapitre 01/animation_game_opening_silent.webm", delay=8.08)

    # Scène 1
    
    # Préchargement des animations dès le début pour éviter les délais
    $ renpy.start_predict("assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-face/classe_portable-face_*.webp")
    $ renpy.start_predict("assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_amazon_loop/PC_amazon_loop_*.webp")
    
    # Préchargement des sprites de personnages
    $ renpy.start_predict("assets/characters/prof/*.webp")
    $ renpy.start_predict("assets/characters/friend_f/*.webp")
    $ renpy.start_predict("assets/characters/friend_m/*.webp")
    
    # Préchargement des voix du joueur pour la version web
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_1.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_2.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_3.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_4.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_5.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_6.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_7.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_8.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_9.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_10.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_11.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_12.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_13.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_14.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_15-1.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_15-1-2.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_15-2.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_15-2-1.ogg")
    $ renpy.start_predict("assets/voices/player_male/chapitre_1/player_m_15-2-2.ogg")
    
    stop music
    
    # Cut direct depuis la vidéo d'ouverture (pas de fondu, pour prolonger le mouvement de la vidéo)
    # We start playing ambient immediately so it's heard during the transition/fade in
    play music "assets/soundtracks/sound_effects/classroom_discussion.ogg" fadein 0.5

    scene bg classroom_empty
    show pc_veille:
        xalign 0.60
        yalign 0.72
        zoom 1.0
    show phone_off:
        xalign 0.68
        yalign 0.85
        zoom 1.0

    # Le prof parle
    # Prof visible dès le début
    show prof neutral_talk at prof_desk
    
    # Crossfade en arrière-plan (ne bloque pas)
    $ renpy.music.play("assets/soundtracks/sound_effects/classrom-discussion-2.ogg", fadeout=1.5, fadein=0.5)

    # Activer voice sustain pour auto-avancer après les voix
    $ _preferences.voice_sustain = True
    
    # Activer le mode Auto-Forward pour que le texte défile tout seul (sans casser le rollback)
    $ Preference("auto-forward", "enable")()
    
    voice "assets/voices/prof_mkt/prof_mkt_1.ogg"
    p "Votre attention s'il vous plaît ! Nous allons parler aujourd'hui d'un outil essentiel pour analyser les forces et les faiblesses d'une entreprise : le SWOT.{nw}"
    
    show prof neutral_idle at prof_desk
    show prof neutral_talk at prof_desk

    voice "assets/voices/prof_mkt/prof_mkt_2.ogg"
    p "Ce cadre permet de structurer une analyse concurrentielle de manière claire et méthodique.{nw}"

    show prof neutral_idle at prof_desk
    show prof neutral_talk at prof_desk

    voice "assets/voices/prof_mkt/prof_mkt_3.ogg"
    p "S pour Strengths, il s’agit des forces, c’est-à-dire des avantages internes d’une entreprise : ce qu’elle fait bien, ses atouts. Par exemple, une marque forte ou une technologie innovante.{nw}"

    show prof neutral_idle at prof_desk
    show prof neutral_talk at prof_desk

    voice "assets/voices/prof_mkt/prof_mkt_4.ogg"
    p "W pour Weaknesses, il s’agit des points faibles de l’entreprise, là où elle rencontre des difficultés : une mauvaise réputation, un produit mal conçu ou un manque de ressources.{nw}"

    show prof neutral_idle at prof_desk
    show prof neutral_talk at prof_desk

    voice "assets/voices/prof_mkt/prof_mkt_5.ogg"
    p "Maintenant O, pour les Opportunités : ce sont les éléments externes qui sont favorables à l’entreprise. Par exemple, une nouvelle tendance de marché, des partenariats possibles…{nw}"

    show prof neutral_idle at prof_desk
    
    # Désactiver le mode auto après la scène
    $ Preference("auto-forward", "disable")()
    $ _preferences.voice_sustain = False
    
    jump ch1_scene_2

label ch1_scene_2:

    # Scène 2
    # Même image (bg classroom)
    # Background audio: classroom_discussion-2.ogg (already playing)

    # L’étudiant, pensif
    #voice "assets/voices/player_male/chapitre_1/player_m_1.ogg"
    #n "(Mais qu’est-ce qu’il raconte ?)"
    $ Preference("auto-forward", "enable")()
    voice "assets/voices/player_male/chapitre_1/player_m_2.ogg"
    n "(Encore le SWOT, sérieusement ?){nw}"
    voice "assets/voices/player_male/chapitre_1/player_m_3.ogg"
    n "(Qu'est-ce que c'est long…){nw}"
    $ Preference("auto-forward", "disable")()


    # Animated objects : Ordinateur portable et smartphone
    # Transition vers background vide pour afficher les objets cliquables
    scene bg classroom_empty
    show prof neutral_idle at prof_desk
    
    # Préchargement des animations pour éviter les saccades
    $ renpy.start_predict("assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-face/classe_portable-face_*.webp")
    $ renpy.start_predict("assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_amazon_loop/PC_amazon_loop_*.webp")
    
    # Réinitialiser les variables d'interaction
    $ ch1_phone_done = False
    $ ch1_pc_done = False

    # Boucle d'interaction : téléphone et PC
    # On garde le prof visible en permanence avec onlayer pour éviter qu'il disparaisse
    
    label .interaction_loop:
        # Si les deux sont faits, continuer automatiquement
        if ch1_phone_done and ch1_pc_done:
            jump .after_interactions
        
        # Réafficher le prof AVANT le screen pour s'assurer qu'il est toujours là
        show prof neutral_idle at prof_desk
        
        call screen ch1_classroom_clicks
        
        # Garder le prof visible pendant les animations
        show prof neutral_idle at prof_desk
        
        if _return == "phone":
            # Animation Instagram sur le téléphone
            $ ch1_phone_done = True
            
            # Garder le PC visible pendant l'animation du phone
            if not ch1_pc_done:
                show pc_led_blink:
                    xalign 0.60
                    yalign 0.72
                    zoom 1.0
            else:
                show pc_veille:
                    xalign 0.60
                    yalign 0.72
                    zoom 1.0
            
            # Cacher le téléphone sur la table pendant l'animation
            hide phone_blink
            hide phone_on
            
            show phone_instagram_anim at phone_position
            pause 6.0
            
            # Remplacer l'animation par la version statique AVANT le dialogue
            hide phone_instagram_anim
            show phone_on:
                xalign 0.68
                yalign 0.85
                zoom 1.0
            
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_male/chapitre_1/player_m_4.ogg"
            n "(pfff, rien de très intéressant...){nw}"
            $ Preference("auto-forward", "disable")()
            
            # Ne pas cacher - le screen prendra le relais
            jump .interaction_loop
            
        elif _return == "pc":
            # Animation Amazon sur le PC
            $ ch1_pc_done = True
            
            # Garder le phone visible pendant l'animation du PC
            if ch1_phone_done:
                show phone_on:
                    xalign 0.68
                    yalign 0.85
                    zoom 1.0
            else:
                show phone_blink:
                    xalign 0.68
                    yalign 0.85
                    zoom 1.0
            
            show pc_amazon_anim at pc_position
            pause 6.0
            
            # Remplacer l'animation par la version statique AVANT le dialogue
            hide pc_amazon_anim
            show pc_veille:
                xalign 0.60
                yalign 0.72
                zoom 1.0
            
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_male/chapitre_1/player_m_5.ogg"
            n "(Si c'est pour faire ça, autant rester chez soi…){nw}"
            $ Preference("auto-forward", "disable")()
            
            # Ne pas cacher - le screen prendra le relais
            jump .interaction_loop
    
    label .after_interactions:
    # Arrêter le préchargement
    $ renpy.stop_predict("assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-face/classe_portable-face_*.webp")
    $ renpy.stop_predict("assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_amazon_loop/PC_amazon_loop_*.webp")
    
    # Cacher tous les éléments interactifs avant de passer au background complet
    hide phone_on
    hide phone_blink
    hide pc_veille
    hide pc_led_blink
    
    # Background vide avec PC et téléphone affichés séparément
    show bg classroom_empty onlayer master with dissolve
    show pc_veille:
        xalign 0.60
        yalign 0.72
        zoom 1.0
    show phone_off:
        xalign 0.68
        yalign 0.85
        zoom 1.0
    
    # Une fois ces deux actions réalisées, le joueur peut passer à la suite
    jump ch1_scene_3

label ch1_scene_3:

    # Scène 3
    # Background audio: classroom_discussion-2.ogg

    $ Preference("auto-forward", "enable")()
    voice "assets/voices/player_male/chapitre_1/player_m_6.ogg"
    n "(Qu’est-ce que je suis fatigué… Et si je fermais les yeux quelques instants ?){nw}"
    $ Preference("auto-forward", "disable")()

    # Yeux assez lourds (statique pour l'instant de réflexion)
    show blink_00 at eyelid_overlay with Dissolve(0.5)

    menu:
        "Fermer les yeux":
            # Action 1 : L’étudiant s’endort
            show eyes_closing_anim at eyelid_overlay
            pause 1.0 
            jump ch1_scene_4

        "Essayer de se concentrer":
            # Action 2
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_male/chapitre_1/player_m_7.ogg"
            n "(C'est trop dur…){nw}"
            $ Preference("auto-forward", "disable")()
            
            show eyes_closing_anim at eyelid_overlay
            pause 1.0
            
            # => Il s'endort
            jump ch1_scene_4

label ch1_scene_4:

    # Scène 4
    # Le professeur s’adresse à l’étudiant
    stop ambient # Coupure nette pour le contraste
    play music "assets/soundtracks/soundtrack_conflict.ogg" fadein 0.0 volume 0.3 # Démarrage brutal (screamer)
   
    # Or loop: play music "assets/soundtracks/soundtrack_conflict-repeat.ogg" loop

    # Cacher l'animation des paupières fermées pour voir la classe en fond (pour tester)
    hide blink_00
    hide eyes_closing_anim

    # [Effet tremblement écran]
    # Zorder 100 pour passer devant le "blanc"/les paupières
    show prof angry_idle at prof_angry_zoom zorder 100
    with vpunch

    # [prof_mkt_7.ogg]
    # Note: File is .mp3 in list
    $ Preference("auto-forward", "enable")()
    voice "assets/voices/prof_mkt/prof_mkt_6.ogg"
    p "Dites-le si je vous dérange ! Avec une telle attitude, vous n’arriverez à rien dans la vie !{nw}"

    menu:
        "Je suis désolé, Monsieur, ça ne se reproduira pas…":
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_male/chapitre_1/player_m_8.ogg"
            n "Je suis désolé, Monsieur, ça ne se reproduira pas…{nw}"
            stop music fadeout 1.0
            
            $ Preference("auto-forward", "disable")()
            
            jump ch1_scene_5

        "Peut-être que c’est votre cours qui ne mène à rien, Monsieur.":
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_male/chapitre_1/player_m_9.ogg"
            n "Peut-être que c’est votre cours qui ne mène à rien, Monsieur.{nw}"
            
            show prof angry_talk
            voice "assets/voices/prof_mkt/prof_mkt_7.mp3"
            p "Non mais ça va pas ?! Sortez immédiatement !{nw}"
            show prof angry_idle

            n "C’est ça, c’est ça…"

            # Quitte la salle. [door_slam.ogg]
            play sound "assets/soundtracks/sound_effects/door_slam.ogg"
            stop music fadeout 1.0
            
            $ Preference("auto-forward", "disable")()
            
            # => [va directement à la scène 6]
            scene black with vpunch # Simulating 'flash' / violent exit
            jump ch1_scene_6

label ch1_scene_5:

    # Scène 5
    # Le prof parle
    scene bg classroom_empty
    show pc_veille:
        xalign 0.60
        yalign 0.72
        zoom 1.0
    show phone_off:
        xalign 0.68
        yalign 0.85
        zoom 1.0
    # Le prof parle
    # Prof visible dès le début
    show prof neutral_talk at prof_desk
    
    $ Preference("auto-forward", "enable")()
    voice "assets/voices/prof_mkt/prof_mkt_8.ogg"
    p "Où est-ce que j’en étais... Ah oui, le SWOT ! Pour vous aider à comprendre cet outil, imaginez que vous devez comparer deux entreprises concurrentes dans le même secteur d’activité.{nw}"
    show prof neutral_idle at prof_desk
    voice "assets/voices/player_male/chapitre_1/player_m_10.ogg"
    n "(Et là, il va nous demander de bosser en groupe…){nw}"

    show prof neutral_talk at prof_desk
    voice "assets/voices/prof_mkt/prof_mkt_9.ogg"
    p "Vous allez maintenant vous diviser en groupes de trois et créer un SWOT pour chacune d’entre elles.{nw}"
    show prof neutral_idle at prof_desk
    voice "assets/voices/player_male/chapitre_1/player_m_11.ogg"
    n "(pfff…){nw}"

    show prof neutral_talk at prof_desk
    voice "assets/voices/prof_mkt/prof_mkt_10.ogg"
    p "Bon, il est déjà 17 heures, le cours d’aujourd’hui touche à sa fin. Pour la prochaine fois, merci de finaliser votre SWOT et de préparer une présentation. Allez, bon week-end tout le monde !{nw}"
    show prof neutral_idle at prof_desk
    voice "assets/voices/player_male/chapitre_1/player_m_12.ogg"
    n "(Enfin! Direction la maison.){nw}"

    stop music fadeout 1.0
    $ Preference("auto-forward", "disable")()

label ch1_scene_6:

    # Scène 6 - Dans le métro
    $ _preferences.voice_sustain = True
    
    # Effacer la classe et passer au noir pour la transition
    scene black with Dissolve(0.5)
    
    # D'abord le son de porte du métro
    play sound "assets/Chapitre 01/2_Métro/sound_door_metro.ogg"
    
    pause 1.49 # Écran noir de transition pendant la durée de la fermeture de la porte
    
    # Lancer le son du métro extérieur en même temps que la vidéo
    play sound "assets/Chapitre 01/2_Métro/sound_metro_outside.ogg"
    
    # Définir et afficher l'animation vidéo du métro qui passe (durée 8 sec, pas de boucle pour éviter le redémarrage au fondu)
    image animation_metro_movie = Movie(play="assets/Chapitre 01/2_Métro/animation_metro.webm", loop=False)
    show animation_metro_movie
    pause 7.5
    
    # Préparer le fond de l'intérieur du métro derrière la vidéo qui tourne
    show bg metro_empty behind animation_metro_movie at metro_shake
    play ambient "assets/soundtracks/sound_effects/metro.ogg" fadein 1.0 volume 0.3
    pause 0.46
    
    # Dissoudre la vidéo pour révéler l'intérieur du métro en mouvement
    hide animation_metro_movie with dissolve
    
    # Ajouter la barre et la main avec leur propre tremblement
    show metro_barre at metro_hand_position, hand_shake
    show metro_hand at metro_hand_position, hand_shake

    show c at metro_right

    # Le/la camarade
    $ Preference("auto-forward", "enable")()
    show c talk at metro_right
    voice "assets/voices/friend_f/friend_f_1.ogg"
    c "Tu trouves pas que les profs en font un peu trop avec leur SWOT ? Ils parlent de ce truc comme si ça allait révolutionner nos vies pro. Au final, c’est juste un tableau avec quatre cases, quoi.{nw}"
    show c at metro_right
    voice "assets/voices/player_male/chapitre_1/player_m_13.ogg"
    n "Grave. Franchement, j’ai l’impression qu’on tourne en rond dans cette formation.{nw}"

    show c f_talk at metro_right 
    voice "assets/voices/friend_f/friend_f_2.ogg"
    c "Ouais, c’est hyper répétitif. On dirait qu’ils recyclent tous le même cours, version PowerPoint différente… Mais bon… faut bien valider, hein.{nw}"
    show c at metro_right
    voice "assets/voices/player_male/chapitre_1/player_m_14.ogg"
    n "Ouais. C’est peut-être ça, le vrai SWOT : S pour souffrir, W pour wifi qui bug, O pour oublier et T pour tenter sa chance ailleurs…{nw}"
    
    $ Preference("auto-forward", "disable")()

    jump ch1_scene_7

label ch1_scene_7:

    # Scène 7
    # Même illustration
    show c at metro_right
    menu:
        "Tu comptes continuer cette formation ?":
            # Action 1
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_male/chapitre_1/player_m_15-1.ogg"
            n "Tu comptes continuer cette formation ?{nw}"

            show c f_talk at metro_right 
            voice "assets/voices/friend_f/friend_f_3.ogg"
            c "Honnêtement… je sais pas. J'ai l'impression de perdre mon temps et de ne rien apprendre. Mais en même temps, j'ai pas vraiment de plan B… et j'ai pas envie de perdre une année.{nw}"
            show c at metro_right
            voice "assets/voices/player_male/chapitre_1/player_m_15-1-2.ogg"
            n "Oui, tu as raison. Bon, je descends ici. Bonne soirée !{nw}"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_4.ogg"
            
            c "Bonne soirée à toi, et à lundi !{nw}"
            show c at metro_right
            $ Preference("auto-forward", "disable")()

        "Tu voudrais pas qu’on fasse un SWOT… juste toi et moi ?":
            # Action 2
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_male/chapitre_1/player_m_15-2.ogg"
            n "Tu voudrais pas qu’on fasse un SWOT… juste toi et moi ?{nw}"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_5.ogg"
            c "Ah ouais ? Et tu mettrais quoi dans mes 'forces', alors ?{nw}"
            show c at metro_right
            voice "assets/voices/player_male/chapitre_1/player_m_15-2-1.ogg"
            n "Hum… un joli sourire, une bonne répartie…{nw}"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_6.ogg"
            c "OK, ok, tu gagnes un point. Mais t’as intérêt à bien bosser en groupe !{nw}"
            show c at metro_right
            voice "assets/voices/player_male/chapitre_1/player_m_15-2-2.ogg"
            n "Promis. Je suis très motivé… Bon, je descends ici. Bonne soirée !{nw}"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_4.ogg"
            c "Bonne soirée à toi, et à lundi !{nw}"
            show c at metro_right
            $ Preference("auto-forward", "disable")()

    # Image pop-up flash qui montre le métro (ou uniquement les roues?) s’arrêter    
    scene black with Dissolve(0.1)
    pause 0.2
    # scene bg metro with Dissolve(0.1)

    stop ambient fadeout 1.0
    $ _preferences.voice_sustain = False
    jump ch1_scene_8
