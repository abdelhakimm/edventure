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
        add "assets/Chapitre 02/icon_superphone.webp" at phone_ring_wave, Transform(align=(0.95, 0.05))
        imagebutton:
            idle "assets/Chapitre 02/icon_superphone.webp"
            at phone_vibrate
            focus_mask True
            action Return("father_call")
    else:
        # Accès au Superphone (Carte)
        imagebutton:
            idle "assets/Chapitre 02/icon_superphone.webp"
            at phone_normal
            focus_mask True
            action Return("open_phone")

    # Flèche / Passage vers la cuisine
    textbutton "➜ Aller à la cuisine":
        xalign 0.05
        yalign 0.50
        text_size 28
        text_color "#ffffff"
        text_outlines [(2, "#000000", 0, 0)]
        action Return("kitchen")


# 2. Écran du Superphone avec icône Carte
screen ch3_superphone_screen():
    modal True
    
    add "superphone_wallpaper" align (0.5, 0.5)
    add "superphone_frame" align (0.5, 0.5)

    # Icône de l'application Carte
    imagebutton:
        idle "icon_map"
        hover Transform("icon_map", matrixcolor=BrightnessMatrix(0.25))
        align (0.5, 0.45)
        focus_mask True
        action Return("map")

    # Bouton pour fermer le téléphone
    textbutton "✖ Fermer":
        align (0.63, 0.18)
        text_size 24
        text_color "#ffffff"
        text_outlines [(2, "#000000", 0, 0)]
        action Return("close_phone")


# 3. Écran de la cuisine
screen ch3_kitchen_screen():
    # Flèche de retour dans la chambre
    textbutton "⬅ Retourner dans la chambre":
        xalign 0.05
        yalign 0.05
        text_size 28
        text_color "#ffffff"
        text_outlines [(2, "#000000", 0, 0)]
        action Return("back_to_bedroom")

    # Vieux journal posé sur la table de la cuisine
    if not ch3_journal_read:
        imagebutton:
            idle Transform("assets/Chapitre 03/1_Cuisine/article_newspaper.webp", size=(180, 120))
            hover Transform("assets/Chapitre 03/1_Cuisine/article_newspaper.webp", size=(190, 130), matrixcolor=BrightnessMatrix(0.2))
            align (0.52, 0.65)
            focus_mask True
            action Return("read_journal")


# 4. Modal de lecture du journal
screen ch3_newspaper_modal():
    modal True
    
    # Fond sombre
    add "#000000cc"
    
    # Affichage agrandi du journal
    add "journal_article"
    
    # Bouton de fermeture
    textbutton "✖ Fermer le journal":
        align (0.85, 0.08)
        text_size 28
        text_color "#ffffff"
        text_outlines [(2, "#000000", 0, 0)]
        action Return("close_journal")


# 5. Modal de saisie du mot de passe ordinateur
screen ch3_pc_password_screen():
    modal True
    
    frame:
        background "#000000ee"
        padding (30, 30)
        align (0.5, 0.5)
        xsize 520
        ysize 280
        
        vbox:
            spacing 25
            align (0.5, 0.5)
            
            text "Entrez le mot de passe" size 26 color "#ffffff" align (0.5, 0.0) outlines [(1, "#000000", 0, 0)]
            
            input:
                id "pwd_input"
                default ""
                length 20
                color "#00ff00"
                align (0.5, 0.5)
            
            hbox:
                spacing 30
                align (0.5, 1.0)
                textbutton "Valider":
                    action Return("submit_password")
                textbutton "Annuler":
                    action Return("cancel_password")


# 6. Écran de la Carte MINDVENTURE (Scène 2)
screen ch3_map_screen():
    modal True
    
    add "bg_map_mindventure"
    
    # Titre de la carte
    text "Carte MINDVENTURE" size 36 color "#ffffff" xalign 0.5 yalign 0.05 outlines [(3, "#000000", 0, 0)]
    
    # Bouton / Écriteau "Chez moi"
    frame:
        align (0.28, 0.45)
        background "#1a237edd"
        padding (15, 10)
        textbutton "🏠 Chez moi":
            text_size 30
            text_color "#ffffff"
            text_hover_color "#ffeb3b"
            action Return("go_home")
            
    # Bouton / Écriteau "Supérette"
    frame:
        align (0.72, 0.58)
        background "#2e7d32dd"
        padding (15, 10)
        textbutton "🛒 Supérette":
            text_size 30
            text_color "#ffffff"
            text_hover_color "#ffeb3b"
            action Return("go_superette")
