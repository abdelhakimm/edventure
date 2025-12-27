screen ch1_hint(text_help):
    frame:
        background "#0008"
        padding (12, 6)
        align (0.5, 0.06)
        text text_help

# ---------- CLASSE : TÉLÉPHONE + ORDINATEUR (avec animations clignotantes) ----------
screen ch1_classroom_clicks():
    # Les deux objets sont affichés en même temps sur la table
    
    # Téléphone - clignote on/off pour attirer l'œil
    if not ch1_phone_done:
        imagebutton:
            idle Transform("phone_blink", zoom=0.5)
            hover Transform("phone_blink_hover", zoom=0.5)
            xalign 0.8
            yalign 0.85
            focus_mask True  # Seuls les pixels visibles sont cliquables
            action Return("phone")
    else:
        # Téléphone cliqué - reste allumé
        add Transform("phone_on", zoom=0.5):
            xalign 0.38
            yalign 0.85

    # Ordinateur - LED clignote pour attirer l'œil
    if not ch1_pc_done:
        imagebutton:
            idle Transform("pc_led_blink", zoom=0.52)
            hover Transform("pc_led_blink_hover", zoom=0.52)
            xalign 0.60
            yalign 0.72
            focus_mask True  # Seuls les pixels visibles sont cliquables
            action Return("pc")
    else:
        # PC cliqué - reste en veille normal
        add Transform("pc_veille", zoom=0.45):
            xalign 0.60
            yalign 0.72

    # Hint si pas encore terminé
    if not (ch1_phone_done and ch1_pc_done):
        use ch1_hint("Clique sur le téléphone et l'ordinateur pour continuer.")

# Screen ZONES cliquables pour la classe (les visuels sont gérés par show dans le script)
screen ch1_classroom_clicks_zones():
    # Les images phone_blink et pc_led_blink sont affichées via show dans ch1_scenes_1_7.rpy
    # Ce screen ne gère que les zones cliquables avec effet hover
    
    # Zone cliquable du téléphone (hover = éclaircit l'image en dessous visuellement)
    if not ch1_phone_done:
        button:
            xalign 0.38
            yalign 0.85
            xysize (200, 150)
            action Return("phone")
            # Effet hover : rectangle semi-transparent
            idle_background None
            hover_background Solid("#ffffff40")
    
    # Zone cliquable du PC
    if not ch1_pc_done:
        button:
            xalign 0.60
            yalign 0.76     # S'aligne avec le visuel (init.rpy)
            xysize (300, 230) # Un peu plus grand pour correspondre au zoom 0.58
            action Return("pc")
            idle_background None
            hover_background Solid("#ffffff40")
    
    # Hint
    if not (ch1_phone_done and ch1_pc_done):
        use ch1_hint("Clique sur le téléphone et l'ordinateur pour continuer.")

# ---------- CHAMBRE : RADIO + ORDINATEUR (avec vraies images) ----------
screen ch1_room_clicks():
    # Les deux objets sont affichés en même temps

    # PC / Zedflix (affiché en premier pour être DERRIÈRE la radio)
    if not ch1_netflix_done:
        imagebutton:
            idle Transform("pc_chambre_veille", zoom=1.0)
            hover Transform("pc_chambre_veille_hover", zoom=1.0)
            xalign 0.10
            yalign 0.55
            focus_mask True  # Seuls les pixels visibles sont cliquables
            action Return("pc")
    else:
        add Transform("pc_chambre_veille", zoom=1.0):
            xalign 0.10
            yalign 0.55

    # Radio / Chaîne Hi-Fi (affiché en second pour être DEVANT le PC)
    if not ch1_radio_done:
        imagebutton:
            idle Transform("radio_veille", zoom=1.0)
            hover Transform("radio_veille_hover", zoom=1.0)
            xalign 0.55
            yalign 0.45
            focus_mask True  # Seuls les pixels visibles sont cliquables
            action Return("radio")
    else:
        add Transform("radio_veille", zoom=1.0):
            xalign 0.55
            yalign 0.45

    # Hint
    if not (ch1_radio_done and ch1_netflix_done):
        use ch1_hint("Active la radio et l'ordinateur pour continuer.")
    else:
        textbutton "Continuer" action Return("done"):
            xalign 0.5 yalign 0.95
            text_size 28
            text_color "#fff"
