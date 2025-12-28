label ch1_scene_1:

    # Scène 1
    
    # NOTE: Les animations utilisent maintenant des vidéos WebM
    # Pas besoin de préchargement - les vidéos sont fluides et légères
    
    stop music
    
    # [Ecran noir => Effet apparition - 4 secondes]
    # We start playing ambient immediately so it's heard during the transition/fade in
    play music "assets/soundtracks/sound_effects/classroom_discussion.ogg" fadein 0.5

    scene bg classroom with Fade(2.0, 0.0, 2.0)

    # Le prof parle
    # Prof visible dès le début
    show prof neutral_talk at prof_desk
    voice "assets/voices/prof_mkt/prof_mkt_1.ogg"

    # Crossfade plus long: 1.5s pour que le bruit de classe reste pendant le début de la voix
    play music "assets/soundtracks/sound_effects/classrom-discussion-2.ogg" fadeout 1.5 fadein 0.5

    p "Votre attention s'il vous plaît ! Nous allons parler aujourd’hui d’un outil essentiel pour analyser les forces et les faiblesses d’une entreprise : le SWOT."
 
    show prof neutral_idle at prof_desk
    show prof neutral_talk at prof_desk

    voice "assets/voices/prof_mkt/prof_mkt_2.ogg"
    p "Ce cadre permet de structurer une analyse concurrentielle de manière claire et méthodique."

    show prof neutral_idle at prof_desk
    show prof neutral_talk at prof_desk

    voice "assets/voices/prof_mkt/prof_mkt_3.ogg"
    p "S pour Strengths, il s’agit des forces, c’est-à-dire des avantages internes d’une entreprise : ce qu’elle fait bien, ses atouts. Par exemple, une marque forte ou une technologie innovante."

    show prof neutral_idle at prof_desk
    show prof neutral_talk at prof_desk

    voice "assets/voices/prof_mkt/prof_mkt_4.ogg"
    voice "assets/voices/prof_mkt/prof_mkt_4.ogg"
    p "W pour Weaknesses, il s’agit des points faibles de l’entreprise, là où elle rencontre des difficultés : une mauvaise réputation, un produit mal conçu ou un manque de ressources."

    show prof neutral_idle at prof_desk
    show prof neutral_talk at prof_desk

    voice "assets/voices/prof_mkt/prof_mkt_5.ogg"
    p "Maintenant O, pour les Opportunités : ce sont les éléments externes qui sont favorables à l’entreprise. Par exemple, une nouvelle tendance de marché, des partenariats possibles…"

    show prof neutral_idle at prof_desk
    jump ch1_scene_2

label ch1_scene_2:

    # Scène 2
    # Même image (bg classroom)
    # Background audio: classroom_discussion-2.ogg (already playing)

    # L’étudiant, pensif
    n "(Mais qu’est-ce qu’il raconte, lui ?)"
    n "(Encore le SWOT, sérieusement ?)"
    n "(Qu’est-ce que c’est long…)"

    # Animated objects : Ordinateur portable et smartphone
    # Transition vers background vide pour afficher les objets cliquables
    scene bg classroom_empty
    show prof neutral_idle at prof_desk
    
    # Préchargement des animations pour éviter les saccades
    $ renpy.start_predict("assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-face/classe_portable-face_*.png")
    $ renpy.start_predict("assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_amazon_loop/PC_amazon_loop_*.png")
    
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
            show phone_instagram_anim at phone_position
            pause 6.0
            n "(Pfff, rien de très intéressant...)"
            hide phone_instagram_anim
            
            jump .interaction_loop
            
        elif _return == "pc":
            # Animation Amazon sur le PC
            $ ch1_pc_done = True
            
            # Afficher le téléphone selon son état
            if ch1_phone_done:
                show phone_on at phone_position
            else:
                show phone_blink at phone_position
                
            show pc_amazon_anim at pc_position
            pause 6.0
            n "(Si c'est pour faire ça, autant rester chez soi…)"
            hide pc_amazon_anim
            
            # Cacher le téléphone temporaire
            if ch1_phone_done:
                hide phone_on
            else:
                hide phone_blink
            
            jump .interaction_loop
    
    label .after_interactions:
    # Arrêter le préchargement
    $ renpy.stop_predict("assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-face/classe_portable-face_*.png")
    $ renpy.stop_predict("assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_amazon_loop/PC_amazon_loop_*.png")
    
    # Utiliser 'show' au lieu de 'scene' pour ne pas effacer le prof
    # Le prof reste visible pendant la transition du background
    show bg classroom onlayer master with dissolve
    
    # Une fois ces deux actions réalisées, le joueur peut passer à la suite
    jump ch1_scene_3

label ch1_scene_3:

    # Scène 3
    # Background audio: classroom_discussion-2.ogg

    n "(Qu’est-ce que je suis fatigué… Et si je fermais les yeux quelques instants ?)"

    # Yeux assez lourds (statique pour l'instant de réflexion)
    show blink_00 at eyelid_overlay with Dissolve(0.5)

    menu:
        "Fermer les yeux":
            # Action 1 : L’étudiant s’endort
            show eyes_closing_anim at eyelid_overlay
            pause 1.0 # Laisser l'animation se jouer
            jump ch1_scene_4

        "Essayer de se concentrer":
            # Action 2
            n "(Je n’arriverai pas à tenir…)"
            
            show eyes_closing_anim at eyelid_overlay
            pause 1.0
            
            # => Il s'endort
            jump ch1_scene_4

label ch1_scene_4:

    # Scène 4
    # Le professeur s’adresse à l’étudiant
    
    stop ambient fadeout 0.5
    play music "assets/soundtracks/soundtrack_conflict.ogg"
    # Or loop: play music "assets/soundtracks/soundtrack_conflict-repeat.ogg" loop

    # [Effet tremblement écran]
    # [Effet tremblement écran]
    # Zorder 100 pour passer devant le "blanc"/les paupières
    show prof angry_idle at prof_angry_zoom zorder 100
    with vpunch

    # [prof_mkt_7.ogg]
    # Note: File is .mp3 in list
    p "Dites-le si je vous dérange ! Avec une telle attitude, vous n’arriverez à rien dans la vie !"

    menu:
        "Je suis désolé, Monsieur, ça ne se reproduira pas…":
            n "Je suis désolé, Monsieur, ça ne se reproduira pas…"
            stop music fadeout 1.0
            jump ch1_scene_5

        "Peut-être que c’est votre cours qui ne mène à rien, Monsieur.":
            n "Peut-être que c’est votre cours qui ne mène à rien, Monsieur."
            
            show prof angry_talk
            voice "assets/voices/prof_mkt/prof_mkt_7.mp3"
            p "Non mais ça va pas ?! Sortez immédiatement !"
            show prof angry_idle

            n "C’est ça, c’est ça…"

            # Quitte la salle. [door_slam.ogg]
            play sound "assets/soundtracks/sound_effects/door_slam.ogg"
            stop music fadeout 1.0
            
            # => [va directement à la scène 6]
            scene black with vpunch # Simulating 'flash' / violent exit
            jump ch1_scene_6

label ch1_scene_5:

    # Scène 5
    # Le prof parle
    scene bg classroom
    # Le prof parle
    # Prof visible dès le début
    show prof neutral_talk at prof_desk
    
    voice "assets/voices/prof_mkt/prof_mkt_8.ogg"
    p "Où est-ce que j’en étais... Ah oui, le SWOT ! Pour vous aider à comprendre cet outil, imaginez que vous devez comparer deux entreprises concurrentes dans le même secteur d’activité."
    show prof neutral_idle at prof_desk

    n "(Et là, il va nous demander de bosser en groupe…)"

    show prof neutral_talk at prof_desk
    voice "assets/voices/prof_mkt/prof_mkt_9.ogg"
    p "Vous allez maintenant vous diviser en groupes de trois et créer un SWOT pour chacune d’entre elles."
    show prof neutral_idle at prof_desk

    n "(Pfffff…)"

    show prof neutral_talk at prof_desk
    voice "assets/voices/prof_mkt/prof_mkt_10.ogg"
    p "Bon, il est déjà 17 heures, le cours d’aujourd’hui touche à sa fin. Pour la prochaine fois, merci de finaliser votre SWOT et de préparer une présentation. Allez, bon week-end tout le monde !"
    show prof neutral_idle at prof_desk

    n "(Time to go home.)"

    stop music fadeout 1.0
    jump ch1_scene_6

label ch1_scene_6:

    # Scène 6 - Dans le métro
    # D'abord le son de porte du métro
    play sound "assets/soundtracks/sound_effects/metro_door.ogg"
    pause 1.5  # Attendre que le son de porte soit entendu
    
    # Ensuite le son ambiant du métro
    play ambient "assets/soundtracks/sound_effects/metro.ogg" fadein 1.0
    pause 0.5  # Petit délai avant l'apparition visuelle
    
    # Maintenant afficher le background avec effet de tremblement
    scene bg metro_empty at metro_shake with Fade(1.0, 0.0, 1.0)
    
    # Ajouter la barre et la main avec leur propre tremblement
    show metro_barre at metro_hand_position, hand_shake
    show metro_hand at metro_hand_position, hand_shake

    show c at metro_right

    # Le/la camarade
    show c talk at metro_right
    voice "assets/voices/friend_f/friend_f_1.ogg"
    c "Tu trouves pas que les profs en font un peu trop avec leur SWOT ? Ils parlent de ce truc comme si ça allait révolutionner nos vies pro. Au final, c’est juste un tableau avec quatre cases, quoi."
    show c at metro_right

    n "Grave. Franchement, j’ai l’impression qu’on tourne en rond dans cette formation."

    show c talk at metro_right
    voice "assets/voices/friend_f/friend_f_2.ogg"
    c "Ouais, c’est hyper répétitif. On dirait qu’ils recyclent tous le même cours, version PowerPoint différente… Mais bon… faut bien valider, hein."
    show c at metro_right

    n "Ouais. C’est peut-être ça, le vrai SWOT :"
    n "S pour souffrir, W pour wifi qui bug, O pour oublier et T pour tenter sa chance ailleurs…"

    jump ch1_scene_7

label ch1_scene_7:

    # Scène 7
    # Même illustration
    show c at metro_right
    menu:
        "Tu comptes continuer cette formation ?":
            # Action 1
            n "Tu comptes continuer cette formation ?"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_3.ogg"
            c "Honnêtement… je sais pas. J'ai l'impression de perdre mon temps et de ne rien apprendre. Mais en même temps, j'ai pas vraiment de plan B… et j'ai pas envie de perdre une année."
            show c at metro_right
            play sound "assets/soundtracks/sound_effects/metro_station.ogg"
            n "Oui, tu as raison. Bon, je descends ici. Bonne soirée !"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_4.ogg"
            c "Bonne soirée à toi, et à lundi !"
            show c at metro_right

        "Tu voudrais pas qu’on fasse un SWOT… juste toi et moi ?":
            # Action 2
            n "Tu voudrais pas qu’on fasse un SWOT… juste toi et moi ?"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_5.ogg"
            c "Ah ouais ? Et tu mettrais quoi dans mes 'forces', alors ?"
            show c at metro_right

            n "Hum… un joli sourire, une bonne répartie…"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_6.ogg"
            c "OK, ok, tu gagnes un point. Mais t’as intérêt à bien bosser en groupe !"
            show c at metro_right
            
            play sound "assets/soundtracks/sound_effects/metro_station.ogg"
            n "Promis. Je suis très motivé… Bon, je descends ici. Bonne soirée !"

            show c talk at metro_right
            voice "assets/voices/friend_f/friend_f_1.ogg"
            c "Bonne soirée à toi, et à lundi !"
            show c at metro_right

    # Image pop-up flash qui montre le métro (ou uniquement les roues?) s’arrêter    
    scene black with Dissolve(0.1)
    pause 0.2
    # scene bg metro with Dissolve(0.1)

    stop ambient fadeout 1.0
    jump ch1_scene_8
