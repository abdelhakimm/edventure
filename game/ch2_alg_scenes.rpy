# ============================================
# CHAPITRE 2 – SCÈNES 4 à 6
# ============================================

# ==========================================================
# 4.1 - SCÈNE CUISINE (dialogue père/sœur/étudiant/La Voix)
# ==========================================================
label ch2_scene_4_1:

    $ _preferences.voice_sustain = True
    
    scene bg_kitchen
    play music "assets/soundtracks/soundtrack_morning.ogg" fadein 2.0 volume 0.6

    # Père frustré entre
    show pere frustre talk at pere_left with dissolve
    voice "assets/voices/father/chapter_2/father_chap2_1.ogg"
    pere "Encore ce foutu message d'erreur sur la machine ! J'ai demandé un café !{nw}"
    show pere frustre at pere_left

    # Sœur amusée entre
    show soeur amusee talk at soeur_right with dissolve
    voice "assets/voices/sister/chapter_2/sister_chap2_1.ogg"
    soeur "Peut-être qu'elle essaie juste de ralentir ta consommation, papa.{nw}"
    show soeur amusee at soeur_right

    # Père
    show pere frustre talk at pere_left
    voice "assets/voices/father/chapter_2/father_chap2_2.ogg"
    pere "Je ne comprends vraiment rien. J'appuie sur 'Start' et rien ne se passe !{nw}"
    show pere frustre at pere_left

    # Etudiant
    voice "assets/voices/player_male/chapter_2/player_m_chap2_8.ogg"
    n "Attends papa, je vais le faire !{nw}"

    # Sœur
    show soeur amusee talk at soeur_right
    voice "assets/voices/sister/chapter_2/sister_chap2_2.ogg"
    soeur "Monsieur veut jouer les baristas maintenant !{nw}"
    show soeur amusee at soeur_right

    # La Voix
    hide pere with dissolve
    hide soeur with dissolve
    voice "assets/voices/a_voice/a_voice_chap2_1.ogg"
    la_voix "Fascinant. Une machine qui suit les règles… face à un humain qui les ignore. Tu peux débloquer la situation, toi ?{nw}"

    jump ch2_scene_4_2


# ==========================================================
# 4.2 - ZOOM MACHINE À CAFÉ (mini-jeu ordre + QCM)
# ==========================================================
label ch2_scene_4_2:

    # Afficher le compteur d'expérience dès cette scène
    show screen exp_counter

    scene bg_cafetiere_zoom with fade
    
    $ ch2_cafe_essai = 0

label .essai_cafe:
    $ ch2_cafe_essai += 1
    $ ch2_cafe_ordre = []
    $ ch2_cafe_slots = {}
    $ ch2_cafe_placed = {}
    
    # Afficher le mini-jeu (boucle pour gérer "Recommencer")
label .cafe_screen:
    call screen ch2_cafe_order()
    
    if _return == "reset":
        $ ch2_cafe_ordre = []
        $ ch2_cafe_slots = {}
        $ ch2_cafe_placed = {}
        jump .cafe_screen
    
    # Quel que soit l'ordre : le café déborde (comme dans le script)
    # Animation café qui déborde
    show cafe_overflow_anim with dissolve
    pause 2.0
    
    # Afficher le message d'erreur
    show bg_cafetiere_erreur with dissolve
    pause 1.0
    
    if ch2_cafe_essai == 1:
        # Premier essai — père sarcastique/agacé
        voice "assets/voices/father/chapter_2/father_chap2_3-1.ogg"
        pere "Génial. J'ai demandé un café, pas un bain de pieds !{nw}"
        
        # Nettoyer les images avant le 2e essai
        hide cafe_overflow_anim
        hide bg_cafetiere_erreur
        scene bg_cafetiere_zoom with dissolve
        
        jump .essai_cafe
        
    else:
        # Deuxième essai — père paniqué/frustré
        voice "assets/voices/father/chapter_2/father_chap2_3-2.ogg"
        pere "Mais ?! Ça déborde ! Arrête-la !{nw}"
    
    # La Voix intervient
    voice "assets/voices/a_voice/a_voice_chap2_2.ogg"
    la_voix "Bah alors, on ne sait pas faire un café ? Deux essais, mais le même résultat. Tu n'as pas l'impression qu'il manque quelque chose ?{nw}"
    
    # QCM
    call screen ch2_cafe_qcm()
    
    $ ch2_cafe_reponse = _return
    
    if ch2_cafe_reponse == "C":
        $ ch2_score += 10
        $ add_experience(10)
        show screen notify("Bonne réponse ! +10 points")
        pause 1.5
    else:
        show screen notify("Ce n'était pas la bonne réponse...")
        pause 1.5
    
    # La Voix explique
    voice "assets/voices/a_voice/a_voice_chap2_3.ogg"
    la_voix "Une machine a besoin d'une liste d'instructions à suivre dans l'ordre, et qui a été prévue à l'avance, comme une recette. En informatique, on appelle ça un algorithme.{nw}"
    voice "assets/voices/a_voice/a_voice_chap2_4.ogg"
    la_voix "Tu as dit 'Faire un café', mais tu n'as pas dit quelle quantité. Tu as dit 'Mettre la tasse', mais tu n'as pas vérifié sa taille.{nw}"
    voice "assets/voices/a_voice/a_voice_chap2_5.ogg"
    la_voix "C'est la règle d'or : un algorithme doit être explicite et gérer toutes les variables. L'implicite n'existe pas pour une machine.{nw}"
    
    # Étudiant pensif
    voice "assets/voices/player_male/chapter_2/player_m_chap2_9.ogg"
    n "(Comment cette voix sait-elle tout ça ?){nw}"

    jump ch2_scene_4_3


# ==========================================================
# 4.3 - SCÈNE CUISINE – RECETTE (ingrédients superposés sur table vide)
# ==========================================================
label ch2_scene_4_3:

    # Table vide comme fond – les ingrédients seront superposés dessus
    scene bg_kitchen with fade
    
    # Père — enthousiaste, il veut se rattraper
    show pere talk at pere_left with dissolve
    voice "assets/voices/father/chapter_2/father_chap2_4.ogg"
    pere "Bon, tant pis pour le café ! Je vais faire des crêpes ! C'est moi qui régale !{nw}"
    show pere at pere_left
    
    # Sœur — frustrée, elle le recadre
    show soeur frustree talk at soeur_right with dissolve
    voice "assets/voices/sister/chapter_2/sister_chap2_3.ogg"
    soeur "Tes crêpes ? Papa, la dernière fois, on a mangé des omelettes à la farine. Laisse-nous faire cette fois !{nw}"
    show soeur frustree at soeur_right
    
    # Cacher les sprites avant le mini-jeu
    hide pere with dissolve
    hide soeur with dissolve
    
    $ ch2_recette_essai = 0

label .essai_recette:
    $ ch2_recette_essai += 1
    $ ch2_farine = 0
    $ ch2_lait = 0
    $ ch2_oeufs = 0
    $ ch2_sucre = 0
    $ ch2_balance_total = 0
    
    # Revenir à la table vide + afficher tous les objets
    scene bg_recette with dissolve
    # zorder = profondeur (plus bas = plus au fond)
    show obj_verre zorder 1
    show obj_saladier zorder 2
    show obj_balance zorder 3
    show obj_recipient zorder 4
    show obj_fouet zorder 5
    show obj_farine zorder 6
    show obj_sucre zorder 7
    show obj_oeufs zorder 8
    show obj_lait zorder 9

label .choix_ingredient:
    # Afficher le screen de recette (hotspots + HUD seulement)
    call screen ch2_recette()
    
    if _return == "done":
        # Ne PAS cacher les objets ici — ils restent visibles
        # pendant l'animation du verre doseur.
        # Le "scene bg_recette_complete" nettoiera tout.
        jump .verif_recette
    
    elif _return == "reset":
        $ ch2_farine = 0
        $ ch2_lait = 0
        $ ch2_oeufs = 0
        $ ch2_sucre = 0
        $ ch2_balance_total = 0
        # Re-show avec les bons zorder
        hide obj_oeufs
        hide obj_etat_lait_20
        hide obj_etat_lait_40
        hide obj_etat_lait_60
        hide obj_etat_lait_80
        show obj_oeufs zorder 8
        jump .choix_ingredient
    
    elif _return == "farine":
        $ ch2_farine += 100
        $ ch2_balance_total += 100
        show screen ch2_balance_popup("+100g")
        hide obj_farine
        show anim_farine zorder 20
        pause 1.0
        hide anim_farine
        show obj_farine zorder 6
        jump .choix_ingredient

    elif _return == "lait":
        $ ch2_lait += 20
        show screen ch2_balance_popup("+20cl")
        hide obj_lait
        if ch2_lait == 20:
            show anim_lait_1 zorder 2
            pause 2.2
            hide anim_lait_1
            show obj_etat_lait_20 zorder 2
        elif ch2_lait == 40:
            hide obj_etat_lait_20
            show anim_lait_2 zorder 2
            pause 2.2
            hide anim_lait_2
            show obj_etat_lait_40 zorder 2
        elif ch2_lait == 60:
            hide obj_etat_lait_40
            show anim_lait_3 zorder 2
            pause 2.2
            hide anim_lait_3
            show obj_etat_lait_60 zorder 2
        else:
            hide obj_etat_lait_60
            hide obj_etat_lait_80
            show anim_lait_4 zorder 2
            pause 2.2
            hide anim_lait_4
            show obj_etat_lait_80 zorder 2
        show obj_lait zorder 9
        jump .choix_ingredient

    elif _return == "oeufs":
        $ ch2_oeufs += 1
        show screen ch2_balance_popup("+1")
        hide obj_oeufs
        show anim_oeuf zorder 20
        pause 1.0
        hide anim_oeuf
        # Afficher la boîte avec un œuf en moins (6 - nb cassés)
        $ _eggs_left = max(6 - ch2_oeufs, 0)
        if _eggs_left == 5:
            show obj_oeufs 5eggs zorder 8
        elif _eggs_left == 4:
            show obj_oeufs 4eggs zorder 8
        elif _eggs_left == 3:
            show obj_oeufs 3eggs zorder 8
        elif _eggs_left == 2:
            show obj_oeufs 2eggs zorder 8
        elif _eggs_left == 1:
            show obj_oeufs 1egg zorder 8
        elif _eggs_left <= 0:
            show obj_oeufs 0eggs zorder 8
        else:
            show obj_oeufs zorder 8
        jump .choix_ingredient

    elif _return == "sucre":
        $ ch2_sucre += 10
        $ ch2_balance_total += 10
        show screen ch2_balance_popup("+10g")
        hide obj_sucre
        show anim_sucre zorder 20
        pause 1.0
        hide anim_sucre
        show obj_sucre zorder 7
        jump .choix_ingredient
    
    else:
        jump .choix_ingredient

label .verif_recette:
    $ recette_ok = ch2_check_recette()
    
    if recette_ok:
        # Animation verre doseur (versement final) — cacher seulement le verre
        hide obj_verre
        show anim_verre_doseur zorder 20
        pause 1.5
        hide anim_verre_doseur
        show obj_verre zorder 1
        
        # Montrer la table complète avec les ingrédients
        scene bg_recette_complete with dissolve
        
        # Points selon l'essai
        if ch2_recette_essai == 1:
            $ ch2_score += 15
            $ add_experience(15)
            show screen notify("+15 points !")
        elif ch2_recette_essai == 2:
            $ ch2_score += 10
            $ add_experience(10)
            show screen notify("+10 points !")
        else:
            $ ch2_score += 5
            $ add_experience(5)
            show screen notify("+5 points !")
        pause 1.5
        
        voice "assets/voices/sister/chapter_2/sister_chap2_4.ogg"
        soeur "Super ! Pour une fois que ça ne ressemble pas à de la pâte à sel !{nw}"
        
        jump ch2_scene_4_4
    else:
        # Échec
        if ch2_recette_essai == 1:
            # Sœur — neutre, elle corrige
            voice "assets/voices/sister/chapter_2/sister_chap2_4-2.ogg"
            soeur "T’es pas fils de breton, toi ! Recommence !{nw}"
            jump .essai_recette
        elif ch2_recette_essai == 2:
            voice "assets/voices/sister/chapter_2/sister_chap2_4-3.ogg"
            soeur "T'as encore fait n'importe quoi, recommence !{nw}"
            jump .essai_recette
            
        else:
            # 3e essai raté : la sœur donne la réponse
            voice "assets/voices/sister/chapter_2/sister_chap2_4-4.ogg"
            soeur "T'as prévu de faire de la pâte à sel ? Il fallait mettre 300 grammes de farine, 60 centilitres de lait, 3 œufs et 40 grammes de sucre. C'est pas si compliqué ! Bon, laisse-moi faire.{nw}"
            
            # Montrer la table complète
            scene bg_recette_complete with dissolve
            
            jump ch2_scene_4_4


# ==========================================================
# 4.4 - SCÈNE CUISINE – REMUER LA PÂTE
# ==========================================================
label ch2_scene_4_4:
    
    # Nettoyer la table des ingrédients restants : on garde le saladier et le fouet
    scene bg_recette with dissolve
    show obj_saladier zorder 2
    show obj_fouet zorder 5
    
    # Animation : récipient se verse dans le saladier
    show anim_recipient zorder 20
    pause 1.5
    hide anim_recipient
    
    # Sœur — neutre, elle donne l'instruction
    voice "assets/voices/sister/chapter_2/sister_chap2_5.ogg"
    soeur "Bon, il est temps de remuer la pâte ! Tu le fais ?{nw}"
    
    $ ch2_melange_essai = 0
    $ ch2_grumeaux = 100

label .essai_melange:
    $ ch2_melange_essai += 1
    $ ch2_grumeaux = 100

label .melange_clic:
    # Afficher le screen mélange (pseudo-code à gauche + hotspot fouet)
    call screen ch2_melange()
    
    if _return == "melanger":
        # Clic sur le fouet => jouer animation + réduire grumeaux
        $ ch2_grumeaux -= 25
        hide obj_fouet
        show anim_batteur_mix zorder 20
        pause 0.9
        hide anim_batteur_mix
        show obj_fouet zorder 5
        jump .melange_clic
    
    elif _return == "done":
        $ melange_ok = (ch2_grumeaux <= 0)
        
        if melange_ok:
            if ch2_melange_essai == 1:
                $ ch2_score += 10
                $ add_experience(10)
                show screen notify("+10 points !")
            else:
                $ ch2_score += 5
                $ add_experience(5)
                show screen notify("+5 points !")
            pause 1.5
            
            # Nettoyer les objets
            hide obj_saladier
            hide obj_balance
            hide obj_verre
            hide obj_recipient
            hide obj_fouet
            hide obj_farine
            hide obj_lait
            hide obj_oeufs
            hide obj_sucre
            voice "assets/voices/father/chapter_2/father_chap2_5.ogg"
            pere "Ah ! Elle est parfaite !{w=1.5}{nw}"
            
            jump ch2_scene_4_5
        else:
            if ch2_melange_essai == 1:
                voice "assets/voices/sister/chapter_2/sister_chap2_6.ogg"
                soeur "Ça ressemble à du ciment là… Recommence !{nw}"
                jump .essai_melange
            else:
                voice "assets/voices/sister/chapter_2/sister_chap2_6-1.ogg"
                soeur "Mais non, tu devais remuer quatre fois !{nw}"
                jump ch2_scene_4_5


# ==========================================================
# 4.5 - SCÈNE CUISINE – CUISSON CRÊPES
# ==========================================================
label ch2_scene_4_5:
    
    # Décor cuisson : plaque + poêle vide
    scene bg_cuisson with dissolve
    show obj_poel_vide zorder 2
    
    # Père donne l'instruction
    voice "assets/voices/father/chapter_2/father_chap2_6.ogg"
    pere "Tu fais cuire les crêpes ? Fais attention à ne pas les laisser brûler !{nw}"
    
    # Animation louche verse la pâte dans la poêle
    show anim_louche zorder 10
    pause 1.5
    hide anim_louche
    
    # Montrer la crêpe blanche (pas cuite)
    show obj_pate_blanche zorder 3
    
    $ ch2_cuisson_essai = 0

label .essai_cuisson:
    $ ch2_cuisson_essai += 1
    $ ch2_cuisson_etat = "pas_cuite"
    
    # Afficher l'état initial visible
    hide obj_pate_doree
    hide obj_pate_brulee
    show obj_pate_blanche zorder 3

label .cuisson_clic:
    # Mini-jeu cuisson
    call screen ch2_cuisson()
    
    if _return == "attendre":
        # Avancer la cuisson et changer l'image
        if ch2_cuisson_etat == "pas_cuite":
            $ ch2_cuisson_etat = "doree"
            hide obj_pate_blanche
            show obj_pate_doree zorder 3
        elif ch2_cuisson_etat == "doree":
            $ ch2_cuisson_etat = "brulee"
            hide obj_pate_doree
            show obj_pate_brulee zorder 3
        # brulee stays brulee
        jump .cuisson_clic
    
    elif _return == "done":
        $ cuisson_ok = (ch2_cuisson_etat == "doree")
        
        if cuisson_ok:
            if ch2_cuisson_essai == 1:
                $ ch2_score += 15
                $ add_experience(15)
                show screen notify("+15 points !")
            elif ch2_cuisson_essai == 2:
                $ ch2_score += 10
                $ add_experience(10)
                show screen notify("+10 points !")
            else:
                $ ch2_score += 5
                $ add_experience(5)
                show screen notify("+5 points !")
            pause 1.5
            
            # Nettoyer
            hide obj_poel_vide
            hide obj_pate_doree
            
            voice "assets/voices/sister/chapter_2/sister_chap2_7.ogg"
            soeur "Ça y est, c'est terminé ? On va se régaler !{w=1.5}{nw}"
            
            jump ch2_scene_5
        else:
            # Nettoyer les pâtes
            hide obj_pate_blanche
            hide obj_pate_doree
            hide obj_pate_brulee
            
            if ch2_cuisson_essai == 1:
                voice "assets/voices/father/chapter_2/father_chap2_7.ogg"
                pere "Heu… Il y a un sérieux problème de cuisson là… Tu peux la refaire ?{w=2.0}{nw}"
                jump .essai_cuisson
                
            elif ch2_cuisson_essai == 2:
                voice "assets/voices/father/chapter_2/father_chap2_8.ogg"
                pere "Non, toujours pas… Essaie encore une fois…{w=1.5}{nw}"
                jump .essai_cuisson
                
            else:
                # 3e essai raté
                voice "assets/voices/father/chapter_2/father_chap2_9.ogg"
                pere "As-tu fait attention à la couleur de la crêpe ? Si elle est dorée, il faut l'enlever. Pas de café, pas de crêpes... On se contentera de pain perdu aujourd'hui...{w=3.0}{nw}"
                
                hide obj_poel_vide
                jump ch2_scene_5


# ==========================================================
# 5 - SCÈNE CHAMBRE JOUR (radio + visio ami + choix)
# ==========================================================
label ch2_scene_5:
    
    # Transition par la cuisine (table vide) : le joueur clique sur la flèche pour aller dans sa chambre
    stop music fadeout 1.0
    $ renpy.music.set_volume(1.0, channel='music')
    play music "assets/soundtracks/soundtrack_empty_room.ogg" fadein 1.0 volume 1.0
    scene bg_kitchen_empty_table with fade
    call screen ch2_kitchen_transition_screen

    
    # Chambre de jour chapitre 2
    scene bg_room_day with fade
    show obj_pc_room_day zorder 2
    show obj_radio_room_day zorder 2

    
    # Musique chambre (placeholder)
    # play music "assets/soundtracks/soundtrack_chambre_jour.ogg" fadein 2.0 volume 0.3
    
    
    # Interaction : radio ou téléphone
    # Pour l'instant, la radio est optionnelle
    # Sonnerie téléphone (boucle)
    play sound "assets/Chapitre 02/ringtone-call.ogg" loop
    $ superphone_ringing = True
    $ phone_disabled = False
    
label .room_interaction:
    call screen ch2_room_clicks
    
    if _return == "radio":
        # Jouer la chanson 2 avec la véritable animation de la radio (65 frames)
        show obj_radio_room_day_anim zorder 2
        $ renpy.music.set_volume(1.0, channel='music')
        play music "assets/soundtracks/radio/À quoi sert vraiment l_exigenceV3.mp3" fadein 1.0 volume 1.0
        
        "{cps=0}{i}Tu veux un corps stylé ?\nRouler en GT ?\nMaison de rêve, vue sur la baie, que le monde soit à tes pieds ?\nTu ferais mieux d'bosser,\nVa bosser, bosser, bosser, bosser…{/i}{/cps}{w=18.0}{nw}"
        
        $ Preference("auto-forward", "enable")()
        n "(Encore une chanson sur le travail ?){nw}"
        $ Preference("auto-forward", "disable")()
        
        stop music fadeout 1.0
        
        # Arrêt de l'animation
        show obj_radio_room_day zorder 2
        
        jump .room_interaction
        
    elif _return == "phone":
        jump .telephone

label .telephone:
    
    $ superphone_ringing = False
    stop sound
    
    # Précharger l'animation de télécommande pour éviter les lags lors de l'activation
    $ renpy.start_predict("doc animation remote")
    
    # Le joueur clique sur l'icône téléphone, le téléphone s’agrandit
    hide screen superphone_icon
    
    # 1. Fond Bagdad + Cadre vide (ils grandissent ensemble au premier plan)
    show expression "assets/Chapitre 02/superphone_bagdad_wallpaper.webp" as phone_bg at superphone_grow zorder 100
    show expression "assets/Chapitre 02/superphone_empty.webp" as phone_frame at superphone_grow zorder 102
    
    # 2. Attendre que le téléphone soit en place (l'animation superphone_grow dure 0.5s)
    pause 1.5
    
    # 3. Le Doc apparaît par-dessus le fond (zorder 101) et SOUS le cadre (zorder 102)
    show doc talk at center, Transform(zoom=0.32, yalign=0.71) zorder 101 with dissolve
    
    # doc_chap2_16
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_16.ogg"
    d "Allô ?! Allô ?! Ah, enfin tu réponds !{nw}"
    
    # player_m_chap2_10 (Doc ne parle pas)
    show doc at center, Transform(zoom=0.32, yalign=0.71) zorder 101
    voice "assets/voices/player_male/chapter_2/player_m_chap2_10.ogg"
    n "Mais…{nw}"
    
    # doc_chap2_17
    show doc talk at center, Transform(zoom=0.32, yalign=0.71) zorder 101
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_17.ogg"
    d "Pas le temps de discuter, j'ai un sérieux problème à résoudre ! Que signifie le fait qu’un algorithme ne comprenne pas l’implicite ?{nw}"
    
    menu ch2_qcm_implicite:
        "Un algorithme peut interpréter le contexte et compléter les informations manquantes à partir de l’intention de l’utilisateur.":
            jump ch2_qcm_implicite_faux
        "Un algorithme traite uniquement les variables et les situations qui ont été explicitement définies.":
            jump ch2_qcm_implicite_vrai
        "Un algorithme peut s’adapter automatiquement à toutes les situations, même non prévues.":
            jump ch2_qcm_implicite_faux
        "Un algorithme fonctionne uniquement lorsqu’il est utilisé dans un programme informatique complexe.":
            jump ch2_qcm_implicite_faux

label ch2_qcm_implicite_vrai:
    show doc talk at center, Transform(zoom=0.32, yalign=0.71) zorder 101
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_17b.ogg"
    d "Mais oui ! C'est bien ça !{nw}"
    $ add_experience(15)
    show screen notify("Vous gagnez 15 points")
    jump ch2_suite_appel

label ch2_qcm_implicite_faux:
    show doc at center, Transform(zoom=0.32, yalign=0.71) zorder 101
    voice "assets/voices/a_voice/a_voice_chap2_7.ogg"
    la_voix "Absolument pas, réfléchis encore.{nw}"
    menu ch2_qcm_implicite_essai2:
        "Un algorithme peut interpréter le contexte et compléter les informations manquantes à partir de l’intention de l’utilisateur.":
            jump ch2_qcm_implicite_faux2
        "Un algorithme traite uniquement les variables et les situations qui ont été explicitement définies.":
            show doc talk at center, Transform(zoom=0.32, yalign=0.71) zorder 101
            voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_17b.ogg"
            d "Mais oui ! C'est bien ça !{nw}"
            $ add_experience(5)
            show screen notify("Vous gagnez 5 points")
            jump ch2_suite_appel
        "Un algorithme peut s’adapter automatiquement à toutes les situations, même non prévues.":
            jump ch2_qcm_implicite_faux2
        "Un algorithme fonctionne uniquement lorsqu’il est utilisé dans un programme informatique complexe.":
            jump ch2_qcm_implicite_faux2

label ch2_qcm_implicite_faux2:
    show doc at center, Transform(zoom=0.32, yalign=0.71) zorder 101
    voice "assets/voices/a_voice/a_voice_chap2_8.ogg"
    la_voix "Mauvaise réponse… Bon, tu devrais y aller quand même, ça va t’être utile.{nw}"
    jump ch2_suite_appel


label ch2_suite_appel:
    # doc_chap2_18
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_18.ogg"
    d "Il faut absolument que tu voies ça, rejoins moi tout de suite !{nw}"
    
    # player_m_chap2_11
    voice "assets/voices/player_male/chapter_2/player_m_chap2_11.ogg"
    n "Doc !{nw}"
    
    # Le Doc montre la télécommande
    show doc talk remote at center, Transform(zoom=0.45, yalign=0.73, xalign=0.52) zorder 101
    
    # doc_chap2_19
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_19.ogg"
    d "Attends-toi à voir quelque chose qui décoiffe !{nw}"
    
    # Lancement de l'animation FX de la télécommande dans le téléphone
    show doc remote idle at center, Transform(zoom=0.45, yalign=0.73, xalign=0.52) zorder 101
    play sound "assets/soundtracks/sound_timemachine_2.ogg"
    show layer master at timetravel_shake_2s
    pause 2.0
    show doc animation remote at center, Transform(zoom=0.45, yalign=0.73, xalign=0.52) zorder 101
    $ renpy.pause(1.15, hard=True)
    show layer master
    
    # Transition directe vers l'écran blanc
    scene expression "#ffffff" as white with Dissolve(0.5)
    pause 2.0
    
    # Tunnel temporel après l'écran blanc
    play sound "assets/Chapitre 02/sound_time_travel.ogg"
    show expression Movie(play="assets/Chapitre 02/animations_time_travel.webm", loop=False) as time_travel with Dissolve(0.5)
    pause 10.0
    
    jump ch2_scene_bagdad


# ==========================================================
# 6 - SCÈNE ALGORITHMIQUE À BAGDAD
# ==========================================================
label ch2_scene_bagdad:
    
    scene expression "assets/Chapitre 02/algoritmi_compressed.webp" with fade
    play music "assets/Chapitre 02/sountrack_sands-of-qamar_compressed.ogg" fadein 1.0 volume 0.5
    
    # player_m_chap2_12
    voice "assets/voices/player_male/chapter_2/player_m_chap2_12.ogg"
    n "Euh… On est où, là ? Et on est quand, au juste ?{nw}"
    
    # doc_chap2_20
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_20.ogg"
    show doc talk at doc_right
    d "Si mes calculs sont exacts, nous sommes au 9ᵉ siècle… à Bagdad !{nw}"
    show doc at doc_right
    
    # player_m_chap2_13
    voice "assets/voices/player_male/chapter_2/player_m_chap2_13.ogg"
    n "À Bagdad ?! Mais pourquoi ?!{nw}"
    
    # doc_chap2_21
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_21.ogg"
    show doc amuse talk at doc_right
    d "Regarde cet homme, c’est Al-Khwârizmî.{nw}"
    show doc amuse at doc_right
    
    # player_m_chap2_14
    voice "assets/voices/player_male/chapter_2/player_m_chap2_14.ogg"
    n "Qui ?{nw}"
    
    # doc_chap2_22
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_22.ogg"
    show doc talk at doc_right
    d "Al-Khwârizmî, un mathématicien persan du 9ᵉ siècle qui a travaillé ici, dans la Maison de la sagesse.{nw}"
    show doc at doc_right
    
    # doc_chap2_23
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_23.ogg"
    show doc amuse talk at doc_right
    d "Tu as déjà entendu parlé de lui !{nw}"
    show doc amuse at doc_right
    
    menu:
        # player_m_chap2_15-1
        "Ah non, jamais, encore un oublié de l’histoire.":
            voice "assets/voices/player_male/chapter_2/player_m_chap2_15-1.ogg"
            n "Ah non, jamais, encore un oublié de l’histoire.{nw}"
            pass
            
        # player_m_chap2_15-2
        "Bien sûr, c'est lui qui a inventé les premières machines programmables.":
            voice "assets/voices/player_male/chapter_2/player_m_chap2_15-2.ogg"
            n "Bien sûr, c'est lui qui a inventé les premières machines programmables.{nw}"
            play sound "assets/Chapitre 02/sound_fail.ogg"
            show screen notify("Mauvaise réponse, tu perds 5 points")
            $ add_experience(-5)
    # doc_chap2_24
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_24.ogg"
    show doc talk at doc_right
    d "Lorsque ses ouvrages ont été traduits en Europe au 12ᵉ siècle, Al-Khwârizmî a été latinisé en Algoritmi, c’est de là que vient le mot algorithme.{nw}"
    show doc at doc_right
    
    # doc_chap2_25
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_25.ogg"
    show doc talk at doc_right
    d "Il est aussi à l’origine du mot algèbre, qui vient du terme arabe al-jabr, qui signifie “réunion” ou “restauration”.{nw}"
    show doc at doc_right
    
    # doc_chap2_26
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_26.ogg"
    show doc amuse talk at doc_right
    d "Ce mot apparaît dans le titre de l’un de ses ouvrages qui introduit des méthodes pour résoudre des équations, étape par étape.{nw}"
    show doc amuse at doc_right
    
    # player_m_chap2_16
    voice "assets/voices/player_male/chapter_2/player_m_chap2_16.ogg"
    n "Attendez… ça veut dire que ce qu’on utilise aujourd’hui a été conceptualisé il y a plus de mille ans ?{nw}"
    
    # doc_chap2_27
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_27.ogg"
    show doc amuse talk at doc_right
    d "Oui, tout a une histoire. D’ailleurs, en parlant d’algorithmes… savais-tu que le premier algorithme moderne a été formalisé par une femme ?{nw}"
    show doc amuse at doc_right
    
    # player_m_chap2_17
    voice "assets/voices/player_male/chapter_2/player_m_chap2_17.ogg"
    n "Par une femme ?{nw}"
    
    # doc_chap2_28
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_28.ogg"
    show doc amuse talk at doc_right
    d "Tout à fait ! Mais impossible de repartir sans énergie… Il nous faut 2 gigawatts pour relancer la machine !{nw}"
    show doc amuse at doc_right
    
   
    # ==============================
    # EXERCICE ALGO
    # ==============================
    call ch2_exercices_bagdad
    
    # Animation du Doc avec la télécommande
    show doc remote idle bagdad zorder 101 at Transform(zoom=0.78, xalign=1.85, yalign=1.0)
    play sound "assets/soundtracks/sound_timemachine_2.ogg"
    show layer master at timetravel_shake_2s
    pause 2.0
    show doc animation remote bagdad zorder 101 at Transform(zoom=1.0, xalign=0.5, yalign=0.5)
    $ renpy.pause(1.65, hard=True)
    show layer master
    
    # Transition directe de fin de scène (sans tunnel temporel, le joueur étant déjà dans le rêve)
    scene expression "#ffffff" as white with Dissolve(0.5)
    pause 2.0
    
    jump ch2_scene_ada


# ==========================================================
# EXERCICE ALGORITHMIQUE BAGDAD (Pseudo-Code)
# ==========================================================
label ch2_exercices_bagdad:
   
    # $ renpy.music.set_volume(0.05, delay=1.0, channel='music') # Retiré pour homogénéiser le volume
    voice "assets/voices/a_voice/a_voice_chap2_8b.ogg"
    la_voix "Il ne peut pas la recharger lui-même, sa machine ? Tu parles d’un chercheur… Bref, c’est comme remuer une pâte à crêpes jusqu’à ce qu’il n’y ait plus de grumeaux.{nw}"
    
    $ current_essai = 1

label .start_exercise:
    $ bagdad_h1 = "___ 1 ___"
    $ bagdad_h2 = "___ 2 ___"
    
    show doc talk at doc_right
    show doc at doc_right

label .loop:
    call screen ch2_bagdad_puzzle_screen
    $ choice = _return
    
    if choice == "validate":
        if bagdad_h1 == "TANT QUE" and bagdad_h2 == "FIN TANT QUE":
            jump .success
        else:
            jump .wrong_answer

label .wrong_answer:
    hide screen ch2_bagdad_puzzle_screen
    
    if current_essai == 1:
        $ current_essai = 2
        voice "assets/voices/a_voice/a_voice_chap2_9.ogg"
        la_voix "Énergie détectée insuffisante. Merci de recommencer.{nw}"
        
        $ bagdad_h1 = "___ 1 ___"
        $ bagdad_h2 = "___ 2 ___"
        jump .loop
        
    elif current_essai == 2:
        $ current_essai = 3
        voice "assets/voices/a_voice/a_voice_chap2_9.ogg"
        la_voix "Énergie détectée insuffisante. Merci de recommencer.{nw}"
        
        $ bagdad_h1 = "___ 1 ___"
        $ bagdad_h2 = "___ 2 ___"
        jump .loop
        
    else:
        voice "assets/voices/a_voice/a_voice_chap2_10.ogg"
        la_voix "Trois erreurs détectées. Assistance pédagogique activée.{nw}"
        
        $ bagdad_h1 = "TANT QUE"
        $ bagdad_h2 = "FIN TANT QUE"
        show screen ch2_bagdad_puzzle_screen
        
        voice "assets/voices/a_voice/a_voice_chap2_11.ogg"
        la_voix "La valeur de départ de la variable gigawatts est de 0. Tant que la valeur de gigawatts est inférieure à 2, l’algorithme ajoute 0,5 gigawatts.{nw}"
        
        voice "assets/voices/a_voice/a_voice_chap2_12.ogg"
        la_voix "L’algorithme recommence cette opération encore et encore jusqu’à atteindre 2 gigawatts.{nw}"
        
        voice "assets/voices/a_voice/a_voice_chap2_13.ogg"
        la_voix "Au bout d'un moment, la condition gigawatts < 2 devient fausse. La boucle s’arrête immédiatement.{nw}"
        
        voice "assets/voices/a_voice/a_voice_chap2_14.ogg"
        la_voix "C’est exactement comme lorsque tu remuais la pâte à crêpes pour enlever les grumeaux : tu continues… tant qu’il reste des grumeaux.{nw}"
        
        hide screen ch2_bagdad_puzzle_screen
        return

label .success:
    hide screen ch2_bagdad_puzzle_screen
    
    if current_essai == 1:
        $ add_experience(15)
    elif current_essai == 2:
        $ add_experience(10)
    else:
        $ add_experience(5)
        
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_28b.ogg"
    show doc amuse talk at doc_right
    d "Parfait, ça fonctionne ! Tu viens d’apprendre l’une des bases de l’algorithmique : les boucles.{nw}"
    show doc amuse at doc_right

    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_28bb.ogg"
    show doc amuse talk at doc_right
    d "Une boucle « tant que » permet de répéter une ou plusieurs instructions. Elle s'arrête lorsque la condition n'est plus vraie.{nw}"
    show doc amuse at doc_right

    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_28c.ogg"
    show doc amuse talk at doc_right
    d "Ici la valeur de départ de la variable gigawatts est de 0. Tant que la valeur de gigawatts est inférieure à 2, l’algorithme ajoute 0,5 gigawatts.{nw}"
    show doc amuse at doc_right

    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_28d.ogg"
    show doc amuse talk at doc_right
    d "Prépare-toi, la machine redémarre !{nw}"
    show doc amuse at doc_right

    return


# ==========================================================
# 7 - SCÈNE ADA LOVELACE EN ANGLETERRE
# ==========================================================
label ch2_scene_ada:
    
    scene expression "assets/Chapitre 02/ada_compressed.webp" with fade
    
    # Répétition musicale
    play music "assets/Chapitre 02/soundtrack_victorian-clockwork-1.ogg" fadein 1.0 volume 0.5
    queue music "assets/Chapitre 02/soundtrack_victorian-clockwork-2.ogg" volume 0.5
    
    # player_m_chap2_18
    voice "assets/voices/player_male/chapter_2/player_m_chap2_18.ogg"
    n "Wow… deux décors, deux ambiances !{nw}"
    
    # doc_chap2_29
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_29.ogg"
    show doc amuse talk at doc_right
    d "En effet. Nous sommes maintenant au 19ᵉ siècle, en Angleterre… en pleine époque victorienne.{nw}"
    show doc amuse at doc_right
    
    # doc_chap2_30
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_30.ogg"
    show doc amuse talk at doc_right
    d "En 1842, Ada Lovelace écrit ce que l’on considère comme le premier algorithme de programmation de l’histoire, et elle le conçoit pour une machine révolutionnaire : la machine analytique de Charles Babbage.{nw}"
    show doc amuse at doc_right
    
    # doc_chap2_31
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_31.ogg"
    show doc amuse talk at doc_right
    d "Cette machine n’a jamais été entièrement construite… mais son principe est fascinant.{nw}"
    show doc amuse at doc_right
    
label ch2_machine_analytique_video_loop:
    # doc_chap2_32 (Nouveau)
    $ Preference("auto-forward", "enable")()
    voice "assets/voices/doc_chap2_32.ogg"
    show doc amuse talk at doc_right
    d "Il s'inspire du métier à tisser mis au point par le Lyonnais Joseph-Marie Jacquard. Regarde comment ça marche.{nw}"
    show doc amuse at doc_right

    $ renpy.movie_cutscene("assets/videos/machine_analytique.webm")

label ch2_machine_analytique_choice_loop:
    # doc_chap2_35 (Nouveau)
    $ Preference("auto-forward", "enable")()
    voice "assets/voices/doc_chap2_35.ogg"
    show doc talk at doc_right
    d "Est-ce que tu comprends maintenant comment un métier à tisser a inspiré la création d'une machine à calculer programmable ? Et comment ce principe a contribué au développement de l'informatique ?{nw}"
    show doc at doc_right

    $ Preference("auto-forward", "disable")()
    menu:
        "Oui, j'ai tout compris.":
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_m_chap2_18a.ogg"
            n "Oui, j'ai tout compris.{nw}"
            
            # doc_chap2_36
            voice "assets/voices/doc_chap2_36.ogg"
            show doc talk at doc_right
            d "Très bien, de toute façon tu pourras revoir la vidéo plus tard si tu veux.{nw}"
            show doc at doc_right

        "Non, relance la vidéo.":
            $ Preference("auto-forward", "enable")()
            voice "assets/voices/player_m_chap2_18b.ogg"
            n "Non, relance la vidéo.{nw}"
            jump ch2_machine_analytique_video_loop

    # EXERCICE ADA - MACHINE ANALYTIQUE
    call ch2_exercices_ada
    
    # player_m_chap2_19
    voice "assets/voices/player_male/chapter_2/player_m_chap2_19.ogg"
    n "Donc… l’informatique, ce n’est pas une invention isolée, mais le résultat d’influences venues de différentes époques, de différentes cultures et de différentes technologies ?{nw}"
    
    # doc_chap2_37
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_37.ogg"
    show doc amuse talk at doc_right
    d "C’est ça, tu as tout compris ! C'est ce qu'on appelle une innovation. Et justement, c’est à partir de ces bases qu’on a créé l’intelligence artificielle.{nw}"
    show doc amuse at doc_right
    
    # doc_chap2_38
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_38.ogg"
    show doc talk at doc_right
    
    play sound "assets/soundtracks/sound_effects/sound-phone.mp3" volume 1.0
    show expression Transform("assets/Chapitre 02/superphone_regular-wallpaper.webp", xysize=(380, 800)) as phone_bg at superphone_grow zorder 100
    show expression Transform("assets/ui/app-time_travel.webp", xysize=(150, 150)) as phone_app_carte at superphone_grow zorder 101
    
    d "Pour te féliciter, je t’offre l’application Voyage dans le temps pour ton superphone, tu en auras besoin pour continuer ton aventure.{nw}"
    $ time_travel_unlocked = True
    show doc at doc_right
    
    show screen notify("Tu obtiens l’application Voyage dans le temps !")

    
    # doc_chap2_39
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_39.ogg"
    show doc amuse talk at doc_right
    d "Ton aventure ne fait que commencer, accroche-toi !{nw}"
    show doc amuse at doc_right
    
    # player_m_chap2_20
    voice "assets/voices/player_male/chapter_2/player_m_chap2_20.ogg"
    n "Et comment je rentre chez moi ?{nw}"
    
    # doc_chap2_40
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_40.ogg"
    show doc amuse talk at doc_right
    d "Comme ça !{nw}"
    show doc amuse at doc_right
    
    # Animation Télécommande du Doc + Shaking + Son machine à voyager (identique Bagdad -> Ada)
    show doc remote idle bagdad zorder 101 at Transform(zoom=0.78, xalign=1.85, yalign=1.0)
    play sound "assets/soundtracks/sound_timemachine_2.ogg"
    show layer master at timetravel_shake_2s
    pause 2.0
    
    show doc animation remote bagdad zorder 101 at Transform(zoom=1.0, xalign=0.5, yalign=0.5)
    $ renpy.pause(1.65, hard=True)
    show layer master
    
    # Transition blanche directe sans attente ni écran noir
    scene expression "#ffffff" as white with Dissolve(0.5)
    pause 0.5
    
    jump ch3_scene_1


# ==========================================================
# FIN DU CHAPITRE 2
# ==========================================================
label ch2_fin:
    stop music fadeout 1.0
    jump ch3_scene_1





# ==========================================================
# EXERCICE ALGO - ADA (MACHINE ANALYTIQUE)
# ==========================================================
label ch2_exercices_ada:
    show doc talk at doc_right
    show doc at doc_right
    
    $ current_essai_ada = 1
    
    $ ada_h1 = "___ 1 ___"
    $ ada_h2 = "___ 2 ___"
    $ ada_h3 = "___ 3 ___"
    
label .loop:
    call screen ch2_ada_puzzle_screen
    $ choice = _return
    
    if choice == "validate":
        if ada_h1 == "si" and ada_h2 == "==" and ada_h3 == "sinon":
            jump .success
        else:
            jump .wrong_answer
    elif choice == True:
        jump .loop

label .wrong_answer:
    hide screen ch2_ada_puzzle_screen
    
    if current_essai_ada == 1:
        $ current_essai_ada = 2
        voice "assets/voices/a_voice/a_voice_chap2_14b.ogg"
        la_voix "Algorithme incorrect. Merci de recommencer.{nw}"
        
        $ ada_h1 = "___ 1 ___"
        $ ada_h2 = "___ 2 ___"
        $ ada_h3 = "___ 3 ___"
        jump .loop
        
    elif current_essai_ada == 2:
        $ current_essai_ada = 3
        voice "assets/voices/a_voice/a_voice_chap2_14.ogg"
        la_voix "Algorithme incorrect. Merci de recommencer.{nw}"
        
        $ ada_h1 = "___ 1 ___"
        $ ada_h2 = "___ 2 ___"
        $ ada_h3 = "___ 3 ___"
        jump .loop
        
    else:
        $ ada_h1 = "si"
        $ ada_h2 = "=="
        $ ada_h3 = "sinon"
        show screen ch2_ada_puzzle_screen
        
        voice "assets/voices/a_voice/a_voice_chap2_15.ogg"
        la_voix "En algorithmique, on utilise une condition avec « SI » pour vérifier si quelque chose est vrai ou faux. Si la condition est vraie, l'algorithme exécute une action. Sinon, il en exécute une autre. C'est aussi simple que ça !{nw}"
        
        hide screen ch2_ada_puzzle_screen
        return

label .success:
    hide screen ch2_ada_puzzle_screen
    
    if current_essai_ada == 1:
        $ add_experience(15)
    elif current_essai_ada == 2:
        $ add_experience(10)
    else:
        $ add_experience(5)
        
    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_36c.ogg"
    show doc amuse talk at doc_right
    d "Bien joué ! Tu viens de comprendre l’autre base de l’algorithmique : les conditions.{nw}"
    show doc amuse at doc_right

    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_36d.ogg"
    show doc amuse talk at doc_right
    d "On utilise une instruction avec « SI » pour vérifier si une condition est vraie ou fausse.{nw}"
    show doc amuse at doc_right

    voice "assets/voices/doc/chapter_2/chapter_2/doc_chap2_36e.ogg"
    show doc amuse talk at doc_right
    d "Si la condition est vraie, l'algorithme exécute une action. Sinon, il en exécute une autre.{nw}"
    show doc amuse at doc_right
    return
