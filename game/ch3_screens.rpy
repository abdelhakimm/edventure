# ---------- ÉCRANS DU CHAPITRE 3 ----------

# 1. Écran interactif de la chambre (Scène 1)
screen ch3_bedroom_clicks():
    
    # Ordinateur (jour)
    imagebutton:
        idle "pc_chambre_day"
        hover Transform("pc_chambre_day", matrixcolor=BrightnessMatrix(0.15))
        at pc_chambre_position
        focus_mask True
        action Return("pc")

    # Radio (jour)
    imagebutton:
        idle "radio_day"
        hover Transform("radio_day", matrixcolor=BrightnessMatrix(0.15))
        at radio_position
        focus_mask True
        action Return("radio")

    # Superphone (Appel du père en attente ou accès carte)
    if not ch3_phone_called:
        # Appel du père en attente : l'icône Superphone vibre
        add Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110)) at phone_ring_wave, Transform(align=(0.95, 0.04))
        imagebutton:
            idle Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110))
            hover Transform("assets/ui/phone_icon_green.webp", xysize=(120, 120))
            at phone_vibrate
            focus_mask True
            action Return("father_call")
    else:
        use superphone_icon

    # Flèche blanche vers la cuisine (à droite, sans texte, avec léger effet fondu)
    imagebutton:
        idle Transform("assets/ui/icon_directional_white_arrow.png", xzoom=-0.76, yzoom=0.76)
        hover Transform("assets/ui/icon_directional_white_arrow.png", xzoom=-0.76, yzoom=0.76, matrixcolor=BrightnessMatrix(0.25))
        align (0.98, 0.5)
        at gentle_arrow_fade
        action Return("kitchen")



# 2. Écran du Superphone avec icônes Carte et Voyage dans le temps
screen ch3_superphone_screen():
    modal True
    
    add "superphone_regular_wallpaper" align (0.5, 0.5)
    add "superphone_frame" align (0.5, 0.5)

    # Grille d'applications dans le téléphone (2 colonnes / 2 lignes)
    grid 2 2:
        align (0.5, 0.40)
        spacing 25

        # Slot 1 (ligne 1, gauche) : Carte
        if is_in_exercise_or_activity():
            imagebutton:
                idle Transform("assets/ui/app_map_small.png", xysize=(100, 100))
                hover Transform("assets/ui/app_map_small.png", xysize=(100, 100), matrixcolor=BrightnessMatrix(0.25))
                action Show("notify", message="Indisponible pendant les exercices et les activités")
        else:
            imagebutton:
                idle Transform("assets/ui/app_map_small.png", xysize=(100, 100))
                hover Transform("assets/ui/app_map_small.png", xysize=(100, 100), matrixcolor=BrightnessMatrix(0.25))
                action [Hide("ch3_superphone_screen"), Jump("ch3_scene_2")]

        # Slot 2 (ligne 1, droite) : Voyage dans le temps
        if time_travel_unlocked:
            if is_in_exercise_or_activity():
                imagebutton:
                    idle Transform("assets/ui/app-time_travel.webp", xysize=(100, 100))
                    hover Transform("assets/ui/app-time_travel.webp", xysize=(100, 100), matrixcolor=BrightnessMatrix(0.25))
                    action Show("notify", message="Indisponible pendant les exercices et les activités")
            else:
                imagebutton:
                    idle Transform("assets/ui/app-time_travel.webp", xysize=(100, 100))
                    hover Transform("assets/ui/app-time_travel.webp", xysize=(100, 100), matrixcolor=BrightnessMatrix(0.25))
                    action [Hide("ch3_superphone_screen"), Jump("ch3_scene_timemachine")]
        else:
            null xysize (100, 100)

        # Slot 3 (ligne 2, gauche) : Inventaire (sous la Carte)
        imagebutton:
            idle Transform("assets/ui/app_inventory.png", xysize=(100, 100))
            hover Transform("assets/ui/app_inventory.png", xysize=(100, 100), matrixcolor=BrightnessMatrix(0.25))
            action [Hide("ch3_superphone_screen"), Show("ch3_inventory_modal")]

        # Slot 4 (ligne 2, droite) : Codex (sous Voyage dans le temps)
        if ch3_codex_unlocked:
            imagebutton:
                idle Transform("assets/ui/app_codex.png", xysize=(100, 100))
                hover Transform("assets/ui/app_codex.png", xysize=(100, 100), matrixcolor=BrightnessMatrix(0.25))
                action [Hide("ch3_superphone_screen"), Show("ch3_codex_modal")]
        else:
            null xysize (100, 100)

    # Bouton fermeture (croix rouge-orange #F15A22 en haut au centre du téléphone)
    textbutton "✖":
        align (0.5, 0.17)
        text_size 28
        text_bold True
        text_color "#F15A22"
        text_hover_color "#f47b4e"
        action Hide("ch3_superphone_screen")



# Écran de la salle de la machine à voyager dans le temps
screen ch3_timemachine_screen():
    modal True
    
    # Flèche blanche à droite vers démo indisponible (légèrement agrandie)
    imagebutton:
        idle Transform("assets/ui/icon_directional_white_arrow.png", xzoom=-0.76, yzoom=0.76)
        hover Transform("assets/ui/icon_directional_white_arrow.png", xzoom=-0.76, yzoom=0.76, matrixcolor=BrightnessMatrix(0.25))
        align (0.98, 0.5)
        at gentle_arrow_fade
        action Return("demo_notice")

    # Superphone
    use superphone_icon

    # Boutons Écran TV sur la Machine à remonter le temps
    # Colonne Gauche
    vbox:
        xpos 100
        ypos 160
        spacing 15

        frame:
            padding (5, 5)
            background Frame(Solid("#ffffff80"), 5, 5)
            hover_background Frame(Solid("#F9A31A"), 5, 5)
            imagebutton:
                idle "assets/Chapitre 03/3_Machine/button_bagdad.webp"
                hover "assets/Chapitre 03/3_Machine/button_bagdad.webp"
                action Return("teleport_bagdad")

        frame:
            padding (5, 5)
            background Frame(Solid("#ffffff80"), 5, 5)
            hover_background Frame(Solid("#F9A31A"), 5, 5)
            imagebutton:
                idle "assets/Chapitre 03/3_Machine/button_london.webp"
                hover "assets/Chapitre 03/3_Machine/button_london.webp"
                action Return("teleport_london")

        frame:
            padding (5, 5)
            background Frame(Solid("#ffffff80"), 5, 5)
            add "assets/Chapitre 03/3_Machine/button_no_signal.webp"

    # Colonne Droite (Boutons non cliquables)
    vbox:
        xpos 1480
        ypos 160
        spacing 15

        frame:
            padding (5, 5)
            background Frame(Solid("#ffffff80"), 5, 5)
            add "assets/Chapitre 03/3_Machine/button_no_signal.webp"
        frame:
            padding (5, 5)
            background Frame(Solid("#ffffff80"), 5, 5)
            add "assets/Chapitre 03/3_Machine/button_no_signal.webp"
        frame:
            padding (5, 5)
            background Frame(Solid("#ffffff80"), 5, 5)
            add "assets/Chapitre 03/3_Machine/button_no_signal.webp"




# 3. Écran de la cuisine
screen ch3_kitchen_screen():
    # Flèche blanche de retour dans la chambre à gauche
    imagebutton:
        idle Transform("assets/ui/icon_directional_white_arrow.png", zoom=0.76)
        hover Transform("assets/ui/icon_directional_white_arrow.png", zoom=0.76, matrixcolor=BrightnessMatrix(0.25))
        xpos 20
        yalign 0.5
        at gentle_arrow_fade
        action Return("back_to_bedroom")

    # Superphone (Appel du père en attente ou accès carte depuis la cuisine)
    if not ch3_phone_called:
        add Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110)) at phone_ring_wave, Transform(align=(0.95, 0.04))
        imagebutton:
            idle Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110))
            hover Transform("assets/ui/phone_icon_green.webp", xysize=(120, 120))
            at phone_vibrate
            focus_mask True
            action Return("father_call")
    else:
        use superphone_icon

    # Vieux journal posé sur la table de la cuisine (masqué une fois lu)
    if not ch3_journal_read:
        imagebutton:
            idle "object_newspaper_table"
            hover "object_newspaper_table_hover"
            align (0.54, 0.75)
            focus_mask True
            action [SetVariable("ch3_journal_read", True), SetVariable("ch3_journal_in_inventory", True), Return("read_journal")]







# 4. Modal de lecture du journal
screen ch3_newspaper_modal():
    modal True
    
    # Clic n'importe où sur l'arrière-plan ferme le modal
    button:
        action [Hide("ch3_newspaper_modal"), Return("close_journal")]
        background None
        xfill True
        yfill True
    
    # Conteneur du journal avec bouton de fermeture bien visible
    fixed:
        align (0.5, 0.5)
        xsize 1100
        ysize 900
        
        # Affichage du journal
        add "journal_article" align (0.5, 0.5)
        
        # Bouton croix de fermeture rouge-orange #F15A22 en haut à droite du journal
        textbutton "✖":
            align (0.95, 0.03)
            text_size 36
            text_bold True
            text_color "#F15A22"
            text_hover_color "#f47b4e"
            action [Hide("ch3_newspaper_modal"), Return("close_journal")]


# 4b. Modal d'inventaire
screen ch3_inventory_modal():
    modal True
    
    button:
        action Hide("ch3_inventory_modal")
        background None
        xfill True
        yfill True
        
    frame:
        align (0.5, 0.5)
        xsize 420
        ysize 300
        padding (25, 20)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        
        vbox:
            spacing 15
            align (0.5, 0.5)
            
            text "Inventaire" size 26 color "#F9A31A" bold True xalign 0.5
            
            if ch3_journal_in_inventory:
                vbox:
                    spacing 5
                    xalign 0.5
                    imagebutton:
                        idle Transform("assets/Chapitre 03/1_Cuisine/object_newspaper.webp", zoom=0.5)
                        hover Transform("assets/Chapitre 03/1_Cuisine/object_newspaper.webp", zoom=0.55, matrixcolor=BrightnessMatrix(0.25))
                        action [Hide("ch3_inventory_modal"), Show("ch3_newspaper_modal")]
                        xalign 0.5
                    text "Journal" size 16 color "#ffffff" xalign 0.5
            else:
                null height 30
                text "Inventaire vide" size 18 color "#888888" xalign 0.5
            
            null height 10
            
            textbutton "✖":
                xalign 0.5
                text_size 26
                text_bold True
                text_color "#F15A22"
                text_hover_color "#f47b4e"
                action Hide("ch3_inventory_modal")






# 5. Modal de saisie du mot de passe ordinateur
screen ch3_pc_password_screen():
    modal True
    
    frame:

        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        padding (35, 30)
        align (0.5, 0.5)
        xsize 480
        ysize 260
        
        vbox:
            spacing 20
            xalign 0.5
            yalign 0.5
            
            text "Entrez le mot de passe" size 26 color "#ffffff" bold True xalign 0.5 outlines [(2, "#000000", 0, 0)]
            
            # Champ de saisie noir avec texte orange #F9A31A
            frame:
                background Solid("#000000")
                xalign 0.5
                xsize 280
                ysize 50
                padding (10, 5)
                
                input:
                    id "input"
                    default ""
                    length 20
                    color "#F9A31A"
                    size 28
                    xalign 0.5
                    yalign 0.5
            
            null height 5
            
            # Boutons Annuler (gauche) et Valider (droite)
            hbox:
                spacing 60
                xalign 0.5
                
                textbutton "Annuler":
                    action Return("cancel_password")
                    text_size 22
                    text_color "#ffffff"
                    text_hover_color "#F9A31A"
                    text_outlines [(1, "#000000", 0, 0)]
                
                textbutton "Valider":
                    action Return("submit_password")
                    text_size 22
                    text_color "#ffffff"
                    text_hover_color "#F9A31A"
                    text_outlines [(1, "#000000", 0, 0)]



# 6. Écran de la Carte MINDVENTURE (Scène 2)
screen ch3_map_screen():
    modal True
    
    add "bg_map_mindventure"
    
    # Bouton téléphone vert en haut à droite sur la carte
    use superphone_icon

    # Bouton "Chez moi" (maison en haut à gauche)
    frame:
        align (0.20, 0.18)
        padding (18, 10)
        background Frame(Solid("#1a237ecc"), 8, 8)
        hover_background Frame(Solid("#283593ee"), 8, 8)
        textbutton "🏠 Chez moi":
            text_size 26
            text_bold True
            text_color "#ffffff"
            text_hover_color "#F9A31A"
            text_outlines [(2, "#000000", 0, 0)]
            action Return("go_home")
            
    # Bouton "Supérette" (bâtiment commercial à gauche)
    frame:
        align (0.08, 0.54)
        padding (18, 10)
        background Frame(Solid("#2e7d32cc"), 8, 8)
        hover_background Frame(Solid("#388e3cee"), 8, 8)
        textbutton "🛒 Supérette":
            text_size 26
            text_bold True
            text_color "#ffffff"
            text_hover_color "#F9A31A"
            text_outlines [(2, "#000000", 0, 0)]
            action Return("go_superette")

    # Bouton "Centre de formation" (toujours cliquable)
    frame:
        align (0.92, 0.18)
        padding (18, 10)
        background Frame(Solid("#6a1b9acc"), 8, 8)
        hover_background Frame(Solid("#8e24aaee"), 8, 8)
        textbutton "🏫 Centre de formation":
            text_size 26
            text_bold True
            text_color "#ffffff"
            text_hover_color "#F9A31A"
            text_outlines [(2, "#000000", 0, 0)]
            if not ch3_visited_superette:
                action Show("ch3_map_not_started_modal")
            else:
                action Show("ch3_quest_confirm_modal")


screen ch3_map_not_started_modal():
    modal True
    zorder 200
    frame:
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        align (0.5, 0.5)
        xsize 680
        padding (35, 30)
        vbox:
            spacing 20
            text "Information" size 30 color "#F9A31A" bold True xalign 0.5
            text "La formation n’a pas encore commencé, revenez plus tard." size 20 color "#ffffff" xalign 0.5
            textbutton "Fermer":
                xalign 0.5
                action Hide("ch3_map_not_started_modal")
                idle_background Frame(Solid("#F15A22"), 8, 8)
                hover_background Frame(Solid("#FF723B"), 8, 8)
                text_color "#ffffff"
                text_hover_color "#ffffff"
                text_bold True
                text_size 20
                padding (30, 8)

screen ch3_quest_confirm_modal():
    modal True
    zorder 200
    frame:
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        xalign 0.5
        yalign 0.5
        xsize 750
        padding (35, 35)
        vbox:
            spacing 20
            text "À l'écoute des clients" size 34 color "#F9A31A" bold True xalign 0.5
            text "{b}Durée moyenne :{/b} 20 minutes" size 22 color "#ffffff"
            vbox:
                spacing 8
                text "{b}Objectifs pédagogiques :{/b}" size 22 color "#ffffff"
                text "• Distinguer analyse quantitative et analyse qualitative ;" size 20 color "#e0e0e0"
                text "• Sélectionner des données pertinentes à l'aide de règles de décision ;" size 20 color "#e0e0e0"
                text "• Utiliser une intelligence artificielle pour analyser et synthétiser des avis clients ;" size 20 color "#e0e0e0"
                text "• Interpréter les résultats afin d'orienter une prise de décision, tout en identifiant les limites des données disponibles." size 20 color "#e0e0e0"
            hbox:
                xalign 0.5
                spacing 30
                textbutton "Fermer":
                    action Hide("ch3_quest_confirm_modal")
                    idle_background Frame(Solid("#F15A22"), 10, 10)
                    hover_background Frame(Solid("#FF723B"), 10, 10)
                    text_color "#ffffff"
                    text_hover_color "#ffffff"
                    text_bold True
                    text_size 20
                    padding (25, 10)
                textbutton "Commencer":
                    action [Hide("ch3_quest_confirm_modal"), Return("go_training")]
                    idle_background Frame(Solid("#50B748"), 10, 10)
                    hover_background Frame(Solid("#62CC59"), 10, 10)
                    text_color "#ffffff"
                    text_hover_color "#ffffff"
                    text_bold True
                    text_size 20
                    padding (25, 10)

screen ch3_tree_problem_qcm_screen():
    modal True
    zorder 200
    
    frame:
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        xalign 0.5
        yalign 0.5
        xsize 850
        padding (35, 30)
        
        vbox:
            spacing 20
            text "Quel est le problème avec cet arbre de décision ?" size 26 color "#F9A31A" bold True xalign 0.5 text_align 0.5
            
            null height 10
            
            vbox:
                spacing 12
                xalign 0.5
                
                textbutton "A. Il contient trop d'étapes.":
                    style "ch2_qcm_button"
                    action Return("A")
                    xsize 780
                    
                textbutton "B. Une IA ne peut pas utiliser un arbre de décision.":
                    style "ch2_qcm_button"
                    action Return("B")
                    xsize 780
                    
                textbutton "C. Les avis anciens devraient être automatiquement ignorés.":
                    style "ch2_qcm_button"
                    action Return("C")
                    xsize 780
                    
                textbutton "D. Une des règles n'est pas définie assez précisément.":
                    style "ch2_qcm_button"
                    action Return("D")
                    xsize 780


# 7. Écran de fin de Démo Mindventure
screen ch3_demo_end_screen():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 1120
        ysize 840
        padding (40, 30)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        
        vbox:
            spacing 18
            align (0.5, 0.5)
            
            text "Merci d'avoir joué à la démo de Mindventure !" size 30 color "#F9A31A" bold True align (0.5, 0.0) text_align 0.5 outlines [(2, "#000000", 0, 0)]
            
            null height 4
            
            text "Ce projet est encore en développement, et vos retours sont essentiels pour nous aider à créer la meilleure expérience possible." size 18 color "#ffffff" text_align 0.5 align (0.5, 0.0)
            
            text "Si vous avez 5 minutes, nous vous invitons à répondre au questionnaire ci-dessous :" size 18 color "#ffffff" text_align 0.5 align (0.5, 0.0)
            
            null height 8
            
            textbutton "👉 Accéder au questionnaire":
                align (0.5, 0.5)
                text_size 24
                text_bold True
                text_color "#ffffff"
                padding (25, 12)
                background Frame("#50B748", 8, 8)
                hover_background Frame("#64c45c", 8, 8)
                action OpenURL("https://forms.gle/3WU4ES5fSn12NX9Z9")
            
            null height 8
            
            text "Le questionnaire est 100 % anonyme." size 17 color "#F9A31A" text_align 0.5 align (0.5, 0.0) bold True
            
            text "Merci pour le temps que vous nous avez accordé et pour votre contribution au développement de Mindventure.\n\nNous espérons vous retrouver très bientôt pour la suite de l'aventure !" size 17 color "#e2e8f0" text_align 0.5 align (0.5, 0.0)
            
            null height 6
            
            text "L'équipe Mindventure" size 19 color "#F9A31A" bold True align (0.5, 0.0)





