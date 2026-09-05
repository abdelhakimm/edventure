# ============================================
# CHAPITRE 2 – SCREENS (MINI-JEUX CUISINE)
# ============================================

default player_experience = 0

screen exp_counter():
    zorder 100
    frame:
        xalign 0.5
        yalign 0.02
        padding (30, 15)
        background None
        
        hbox:
            spacing 15
            yalign 0.5
            text "Expérience" size 26 color "#F9A31A" bold True outlines [(2, "#000", 0, 0)]

            text "★ [player_experience]" size 28 color "#FFF" bold True outlines [(2, "#000", 0, 0)]

init python:
    def add_experience(amount):
        """Ajoute ou retire de l'expérience en faisant défiler le compteur.
        La durée du défilement est calée sur la durée estimée du son.
        """
        # Volume réduit pour ne pas couvrir les voix
        renpy.sound.set_volume(0.2, channel="sound")
        if amount < 0:
            renpy.sound.play("assets/Chapitre 02/sound_fail.ogg", channel="sound")
            step_delay = 0.2
            for i in range(abs(amount)):
                store.player_experience = max(0, store.player_experience - 1)
                renpy.restart_interaction()
                renpy.pause(step_delay)
        else:
            if amount >= 15:
                renpy.sound.play("assets/soundtracks/sound_effects/gain_15points.ogg", channel="sound")
                step_delay = 0.17
            elif amount >= 10:
                renpy.sound.play("assets/soundtracks/sound_effects/gain_10points.ogg", channel="sound")
                step_delay = 0.16
            else:
                renpy.sound.play("assets/soundtracks/sound_effects/gain_5points.ogg", channel="sound")
                step_delay = 0.32
            
            for i in range(amount):
                store.player_experience += 1
                renpy.restart_interaction()
                renpy.pause(step_delay)


# ---------- 4.2 : MACHINE À CAFÉ – DRAG & DROP DES ÉTAPES ----------

# Mapping numéro → texte des étapes
init python:
    ch2_cafe_etapes = {
        1: "Remplir le réservoir d'eau.",
        2: "Allumer la machine.",
        3: "Placer une tasse sous le bec.",
        4: "Attendre le préchauffage.",
        5: "Insérer une dosette.",
        6: "Appuyer sur Start."
    }
    
    # Ordre mélangé pour l'affichage initial
    ch2_cafe_shuffle = [6, 1, 5, 4, 2, 3]
    
    # Positions Y de départ de chaque étape (mélangées) et des slots
    # Résolution : 1920x1080
    # Étapes départ : colonne x=1050, slots : colonne x=1420
    ch2_slot_y = {}      # slot_num -> y position
    ch2_step_start = {}  # step_num -> (x, y) initial position
    
    for _i in range(len(ch2_cafe_shuffle)):
        _y = 260 + _i * 75
        ch2_slot_y[_i + 1] = _y
        _step = ch2_cafe_shuffle[_i]
        ch2_step_start[_step] = (1050, _y)
    
    # Dict pour tracker quel slot contient quel step
    ch2_cafe_slots = {}  # slot_num -> step_num
    ch2_cafe_placed = {} # step_num -> slot_num (inverse)
    
    def ch2_cafe_drag_placed(drags, drop):
        """Callback quand un step est droppé sur un slot."""
        if drop is None:
            return
        
        dragged = drags[0]
        step_num = int(dragged.drag_name.replace("step_", ""))
        slot_num = int(drop.drag_name.replace("slot_", ""))
        
        # Si le slot est déjà occupé, ne rien faire
        if slot_num in store.ch2_cafe_slots:
            return
        
        # Si ce step est déjà placé ailleurs, le libérer
        if step_num in store.ch2_cafe_placed:
            old_slot = store.ch2_cafe_placed[step_num]
            del store.ch2_cafe_slots[old_slot]
        
        # Placer le step dans le slot
        store.ch2_cafe_slots[slot_num] = step_num
        store.ch2_cafe_placed[step_num] = slot_num
        
        # Snapper le step à la position du slot
        slot_x = 1420
        slot_y = ch2_slot_y[slot_num]
        dragged.snap(slot_x, slot_y, 0.15)
        
        # Reconstruire l'ordre
        store.ch2_cafe_ordre = []
        for i in range(1, 9):
            if i in store.ch2_cafe_slots:
                store.ch2_cafe_ordre.append(store.ch2_cafe_slots[i])
        
        renpy.restart_interaction()
    
    def ch2_reset_cafe():
        store.ch2_cafe_ordre = []
        store.ch2_cafe_display = "(aucun)"
        store.ch2_cafe_slots = {}
        store.ch2_cafe_placed = {}
        renpy.restart_interaction()

screen ch2_cafe_order():
    modal True
    
    # Titre
    text "Remets chaque étape dans l’ordre pour faire un café." xalign 0.8 ypos 180:
        size 30
        color "#F9A31A"
        bold True
        outlines [(2, "#000", 0, 0)]
    
    # Boutons en bas à droite
    hbox:
        xalign 0.85
        ypos 750
        spacing 20
        
        textbutton "Recommencer":
            action Return("reset")
            text_size 22
            text_color "#fff"
            padding (24, 12)
            background Frame("#F15A22", 8, 8)
            hover_background Frame("#f47b4e", 8, 8)

        if len(ch2_cafe_slots) == len(ch2_cafe_shuffle):
            textbutton "Valider":
                action Return("done")
                text_size 22
                text_color "#fff"
                padding (24, 12)
                background Frame("#4CAF50", 8, 8)
                hover_background Frame("#66BB6A", 8, 8)
        else:
            textbutton "Valider":
                action NullAction()
                text_size 22
                text_color "#888888"
                padding (24, 12)
                background Frame("#333333", 8, 8)


    
    draggroup:
        
        # ── SLOTS (zones de dépôt) à droite ──
        for slot_i in range(1, len(ch2_cafe_shuffle) + 1):
            drag:
                drag_name ("slot_" + str(slot_i))
                draggable False
                droppable True
                xpos 1420
                ypos ch2_slot_y[slot_i]
                
                frame:
                    xsize 430
                    ysize 65
                    padding (12, 8)
                    if slot_i in ch2_cafe_slots:
                        background Frame("#2F4560", 8, 8)
                    else:
                        background Frame("#2F456088", 8, 8)
                    
                    hbox:
                        spacing 10
                        yalign 0.5
                        text (str(slot_i) + ".") size 24 color "#F9A31A" bold True min_width 40 yalign 0.5

                        if slot_i in ch2_cafe_slots:
                            text ch2_cafe_etapes[ch2_cafe_slots[slot_i]] size 17 color "#ffffff" yalign 0.5
                        else:
                            text "Dépose une étape ici..." size 16 color "#94a3b8" yalign 0.5
        
        # ── ÉTAPES DRAGGABLES (à gauche des slots) ──
        for step_num in ch2_cafe_shuffle:
            drag:
                drag_name ("step_" + str(step_num))
                draggable True
                droppable False
                dragged ch2_cafe_drag_placed
                xpos ch2_step_start[step_num][0]
                ypos ch2_step_start[step_num][1]
                
                frame:
                    xsize 430
                    ysize 65
                    padding (12, 8)
                    if step_num in ch2_cafe_placed:
                        background Frame("#2F4560", 8, 8)
                    else:
                        background Frame("#2F4560", 8, 8)
                        hover_background Frame("#3a577a", 8, 8)
                    
                    text ch2_cafe_etapes[step_num]:
                        size 16
                        yalign 0.5
                        color "#ffffff"


# ---------- 4.2 : QCM CAFÉ ----------
screen ch2_cafe_qcm():
    modal True
    
    frame:
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        align (0.5, 0.5)
        xsize 820
        padding (35, 30)

        vbox:
            spacing 18
            
            text "Tu n'as pas l'impression qu'il manque quelque chose ?" style "ch2_minigame_title"
            
            null height 5
            
            textbutton "A. Si… j'ai l'impression qu'il manque juste une étape. Un truc tout bête..." action Return("A") style "ch2_qcm_button" text_color "#ffffff" text_hover_color "#ffffff"
            textbutton "B. Oui, il manque un bouton \"FAIRE UN CAFÉ\" sur la machine." action Return("B") style "ch2_qcm_button" text_color "#ffffff" text_hover_color "#ffffff"
            textbutton "C. Une machine ne devine rien. Si une variable ou une situation n'a pas été prévue à l'avance, tout le système se bloque." action Return("C") style "ch2_qcm_button" text_color "#ffffff" text_hover_color "#ffffff"
            textbutton "D. Il y a tout simplement trop d'étapes." action Return("D") style "ch2_qcm_button" text_color "#ffffff" text_hover_color "#ffffff"



# ---------- 4.3 : RECETTE CRÊPES ----------
# ---------- POPUP +valeur au dessus de la balance ----------
transform balance_popup_float:
    alpha 0.0 yoffset 20
    easein 0.3 alpha 1.0 yoffset 0
    pause 1.5
    easeout 1.0 alpha 0.0 yoffset -80

screen ch2_balance_popup(amount):
    tag balance_popup
    zorder 50
    
    text amount:
        xalign 0.5
        yalign 0.5
        size 80
        color "#f4a460"
        bold True
        at balance_popup_float
    
    timer 2.8 action Hide("ch2_balance_popup")

screen ch2_recette():
    modal True
    
    # Hotspots cliquables positionnés sur chaque ingrédient (les images sont dans la scène)
    # Positions approximatives des objets sur le canvas 1920x1080
    text "Clique sur les ingrédients pour réaliser la recette \n en respectant les instructions du code." xalign 0.5 ypos 120:
        size 34
        color "#F9A31A"
        bold True
        outlines [(2, "#000", 0, 0)]

    # Farine (sac FLOUR) — en bas centre-droite
    button:
        xpos 1300 ypos 485
        xsize 250 ysize 250
        action Return("farine")
        background None
        hover_foreground Transform("assets/ui/hover_glow_rect.webp", xsize=200, ysize=200, xalign=0.5, yalign=0.5)
    
    # Sucre (sac SUGAR) — milieu droite, plus petit
    button:
        xpos 1235 ypos 667
        xsize 170 ysize 190
        action Return("sucre")
        background None
        hover_foreground Transform("assets/ui/hover_glow_rect.webp", xsize=150, ysize=150, xalign=0.5, yalign=0.5)
    
    # Lait (brique MILK) — tout à droite
    button:
        xpos 1690 ypos 620
        xsize 170 ysize 280
        action Return("lait")
        background None
        hover_foreground Transform("assets/ui/hover_glow_rect.webp", xsize=170, ysize=280, xalign=0.5, yalign=0.5)
    
    # Œufs (boîte d'œufs) — droite
    button:
        xpos 1445 ypos 650
        xsize 250 ysize 230
        action Return("oeufs")
        background None
        hover_foreground Transform("assets/ui/hover_glow_rect.webp", xsize=180, ysize=180, xalign=0.5, yalign=0.5)
    
    # ---------- HUD : Pseudo-code + boutons ----------
    frame:
        xalign 0.02
        yalign 0.02
        padding (25, 20)
        xsize 380
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        
        vbox:
            spacing 6
            
            text "Algorithme recette" size 28 color "#f4a460" bold True xalign 0.5
            
            null height 8
            
            # Pseudo-code avec valeurs dynamiques (Coloration IDE)
            $ ok_far = "#98C379" if ch2_farine == 300 else "#abb2bf"
            $ err_far = "#E06C75" if ch2_farine > 300 else "#abb2bf"
            text "{size=24}{color=#C678DD}si{/color} ({color=#61AFEF}farine{/color} {color=#56B6C2}=={/color} {color=#D19A66}300{/color})     {/size}"
            text "{size=24}    {color=#C678DD}alors{/color} {color=[ok_far]}OK{/color}{/size}"
            text "{size=24}    {color=#C678DD}sinon{/color} {color=[err_far]}erreur{/color}{/size}"
            
            $ ok_lait = "#98C379" if ch2_lait == 60 else "#abb2bf"
            $ err_lait = "#E06C75" if ch2_lait > 60 else "#abb2bf"
            text "{size=24}{color=#C678DD}et si{/color} ({color=#61AFEF}lait{/color} {color=#56B6C2}=={/color} {color=#D19A66}60{/color})     {/size}"
            text "{size=24}    {color=#C678DD}alors{/color} {color=[ok_lait]}OK{/color}{/size}"
            text "{size=24}    {color=#C678DD}sinon{/color} {color=[err_lait]}erreur{/color}{/size}"
            
            $ ok_oeufs = "#98C379" if ch2_oeufs == 3 else "#abb2bf"
            $ err_oeufs = "#E06C75" if ch2_oeufs > 3 else "#abb2bf"
            text "{size=24}{color=#C678DD}et si{/color} ({color=#61AFEF}oeufs{/color} {color=#56B6C2}=={/color} {color=#D19A66}3{/color})      {/size}"
            text "{size=24}    {color=#C678DD}alors{/color} {color=[ok_oeufs]}OK{/color}{/size}"
            text "{size=24}    {color=#C678DD}sinon{/color} {color=[err_oeufs]}erreur{/color}{/size}"
            
            $ ok_sucre = "#98C379" if ch2_sucre == 40 else "#abb2bf"
            $ err_sucre = "#E06C75" if ch2_sucre > 40 else "#abb2bf"
            text "{size=24}{color=#C678DD}et si{/color} ({color=#61AFEF}sucre{/color} {color=#56B6C2}=={/color} {color=#D19A66}40{/color})     {/size}"
            text "{size=24}    {color=#C678DD}alors{/color} {color=[ok_sucre]}OK{/color}{/size}"
            text "{size=24}    {color=#C678DD}sinon{/color} {color=[err_sucre]}erreur{/color}{/size}"
            
            null height 15
            
            textbutton "Terminé" action Return("done") style "ch2_action_button" xalign 0.5
            textbutton "Recommencer" action Return("reset") style "ch2_reset_button" xalign 0.5

    
    # ---------- BALANCE : affichage du total sous la balance ----------
    frame:
        xpos 860
        ypos 760
        xsize 98
        ysize 34
        padding (10, 6)
        background Frame("#111111cc", 6, 6)
        at Transform(rotate=8)
        
        text "[ch2_balance_total]" size 24 color "#f4a460" bold True xalign 0.5 yalign 0.5

    # ---------- LAIT : affichage du total sous le verre doseur ----------
    frame:
        xpos 711
        ypos 740
        xsize 98
        ysize 34
        padding (10, 6)
        background Frame("#111111cc", 6, 6)
        
        text "[ch2_lait] cl" size 20 color "#f4a460" bold True xalign 0.5 yalign 0.5


# ---------- 4.4 : REMUER LA PÂTE ----------
screen ch2_melange():
    modal True
    
    # Consigne de jeu affichée à droite, semblable à la recette des ingrédients
    text "Clique sur le fouet pour remuer la pâte \nen respectant les instructions du code." xalign 0.65 ypos 120:
        size 34
        color "#F9A31A"
        bold True
        outlines [(2, "#000", 0, 0)]

        
    # Hotspot sur le fouet pour mélanger (même position que obj_fouet)
    button:
        xpos 1100 ypos 770
        xsize 200 ysize 165
        action Return("melanger")
        background None
        hover_foreground Transform("assets/ui/hover_glow_rect.webp", xsize=150, ysize=150, xalign=0.5, yalign=0.5)
    
    # ---------- HUD : Pseudo-code à gauche ----------
    frame:
        xalign 0.02
        yalign 0.02
        xsize 550
        padding (30, 25)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        
        vbox:
            spacing 6
            
            text "Algorithme mélange" size 28 color "#f4a460" bold True
            
            null height 10
            
            # Pseudo-code coloration syntaxique
            $ c_grum = "#98C379" if ch2_grumeaux <= 0 else "#abb2bf"
            text "{size=26}{color=#C678DD}variable{/color} {color=#61AFEF}grumeaux{/color} {color=#56B6C2}={/color} {color=#D19A66}100{/color}{/size}"
            text "{size=26}{color=#C678DD}Tant que{/color} ({color=#61AFEF}grumeaux{/color} {color=#56B6C2}>{/color} {color=#D19A66}0{/color}):{/size}"
            text "{size=26}    {color=#E06C75}mélanger(){/color}{/size}"
            text "{size=26}    {color=#61AFEF}grumeaux{/color} {color=#56B6C2}={/color} {color=#61AFEF}grumeaux{/color} {color=#56B6C2}-{/color} {color=#D19A66}25{/color}{/size}"
            text "{size=26}{color=#61AFEF}afficher{/color}({color=[c_grum]}\"pâte lisse\"{/color}){/size}"
            
            null height 15
            
            textbutton "Terminé" action Return("done") style "ch2_action_button"

    # ---------- GRUMEAUX : affichage sous le saladier ----------
    frame:
        xpos 960
        ypos 695
        padding (12, 6)
        background Frame("#11111157", 6, 6)
        
        text "grumeaux : [ch2_grumeaux]%" size 32 color "#f4a460" bold True xalign 0.5 yalign 0.5



# ---------- 4.5 : CUISSON CRÊPE ----------
screen ch2_cuisson():
    modal True
    
    # Consigne de jeu affichée à droite
    text "Fais cuire la crêpe \nen respectant les instructions du code." xalign 0.65 ypos 120:
        size 34
        color "#F9A31A"
        bold True
        outlines [(2, "#000", 0, 0)]

        
    # ---------- HUD : Pseudo-code + état ----------
    frame:
        xalign 0.02
        yalign 0.02
        xsize 550
        padding (30, 25)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        
        vbox:
            spacing 6
            
            text "Algorithme cuisson" size 28 color "#f4a460" bold True
            
            null height 10
            
            # Pseudo-code coloration syntaxique IDE
            $ c_cuis = "#98C379" if ch2_cuisson_etat == "doree" else "#abb2bf"
            text "{size=26}{color=#C678DD}bool{/color} {color=#61AFEF}cuisson_ok{/color}{/size}"
            text "{size=26}{color=#C678DD}si{/color} ({color=#61AFEF}couleur_pate{/color} {color=#56B6C2}=={/color} {color=#98C379}\"dorée\"{/color}):{/size}"
            text "{size=26}    {color=#61AFEF}cuisson_ok{/color} {color=#56B6C2}={/color} {color=[c_cuis]}Vrai{/color}{/size}"
            text "{size=26}{color=#C678DD}sinon{/color}:{/size}"
            text "{size=26}    {color=#61AFEF}cuisson_ok{/color} {color=#56B6C2}={/color} {color=#E06C75}Faux (Brûlée){/color}{/size}"
            
            null height 15
            
            textbutton "⏱ Attendre" action Return("attendre") style "ch2_action_button"
            textbutton "✋ Retirer !" action Return("done") style "ch2_action_button"



# ---------- STYLES ----------
style ch2_minigame_title:
    size 26
    color "#F9A31A"
    text_align 0.5

    xalign 0.5
    bold True

style ch2_step_button:
    size 18
    color "#ddd"
    hover_color "#F9A31A"
    xsize 600

style ch2_action_button:
    background Frame("#4CAF50", 8, 8)
    hover_background Frame("#66BB6A", 8, 8)
    padding (20, 10)
    xsize 330

style ch2_action_button_text:
    size 24
    color "#fff"
    bold True
    xalign 0.5

style ch2_reset_button:
    background Frame("#F15A22", 8, 8)
    hover_background Frame("#f47b4e", 8, 8)
    padding (20, 10)
    xsize 330

style ch2_reset_button_text:
    size 24
    color "#fff"
    bold True
    xalign 0.5

style ch2_close_button:
    background Frame("#F15A22", 8, 8)
    hover_background Frame("#f47b4e", 8, 8)
    padding (15, 8)

style ch2_close_button_text:
    size 20
    color "#fff"
    bold True
    xalign 0.5

style ch2_qcm_button is button:
    idle_background Frame(Solid("#000000CC"), 8, 8)
    hover_background Frame(Solid("#F9A31A"), 8, 8)
    xsize 720
    padding (12, 10)

style ch2_qcm_button_text is button_text:
    size 18
    idle_color "#ffffff"
    hover_color "#ffffff"
    outlines []

style ch2_ingredient_button:
    size 20
    color "#ffffff"
    background Frame("#50B748", 8, 8)
    hover_background Frame("#64c45c", 8, 8)
    padding (15, 8)


# ---------- FONCTIONS PYTHON ----------
init python:
    
    # ch2_add_cafe_step et ch2_reset_cafe sont définis plus haut (drag & drop)
    
    def ch2_add_ingredient(ingredient):
        if ingredient == "farine":
            store.ch2_farine += 100
        elif ingredient == "lait":
            store.ch2_lait += 20
        elif ingredient == "oeufs":
            store.ch2_oeufs += 1
        elif ingredient == "sucre":
            store.ch2_sucre += 10
        renpy.restart_interaction()
    
    def ch2_reset_recette():
        store.ch2_farine = 0
        store.ch2_lait = 0
        store.ch2_oeufs = 0
        store.ch2_sucre = 0
        renpy.restart_interaction()
    
    def ch2_check_recette():
        return (store.ch2_farine == 300 and store.ch2_lait == 60 
                and store.ch2_oeufs == 3 and store.ch2_sucre == 40)
    
    def ch2_melanger():
        store.ch2_grumeaux = max(0, store.ch2_grumeaux - 25)
        renpy.restart_interaction()
    
    def ch2_avancer_cuisson():
        if store.ch2_cuisson_etat == "pas_cuite":
            store.ch2_cuisson_etat = "doree"
        elif store.ch2_cuisson_etat == "doree":
            store.ch2_cuisson_etat = "brulee"
        # brulee stays brulee
        renpy.restart_interaction()

# ============================================
# SUPERPHONE ICON & ANIMATIONS
# ============================================
default superphone_unlocked = False
default superphone_ringing = False
default time_travel_unlocked = False

transform phone_idle:
    zoom 1.0 alpha 1.0

transform phone_pulse:
    zoom 1.0
    ease 0.5 zoom 1.08
    ease 0.5 zoom 1.0
    repeat

transform phone_ring_wave:
    zoom 1.0 alpha 0.8
    easeout 1.0 zoom 1.4 alpha 0.0
    pause 0.2
    repeat

screen superphone_icon():
    zorder 100
    
    $ phone_on = is_phone_available()
    
    if phone_on:
        if getattr(store, "superphone_ringing", False):
            # Appel du Doc au Chapitre 2 (l'icône pulse et vibre, le clic lance l'appel du Doc)
            add Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110)) at phone_ring_wave, Transform(align=(0.95, 0.04))
            imagebutton:
                idle Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110))
                hover Transform("assets/ui/phone_icon_green.webp", xysize=(120, 120))
                action Return("phone")
                at phone_pulse, Transform(align=(0.95, 0.04))
        elif not getattr(store, "ch3_phone_called", True):
            # Appel du Père au Chapitre 3 (l'icône pulse et vibre, le clic lance l'appel du Père)
            add Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110)) at phone_ring_wave, Transform(align=(0.95, 0.04))
            imagebutton:
                idle Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110))
                hover Transform("assets/ui/phone_icon_green.webp", xysize=(120, 120))
                action Return("father_call")
                at phone_pulse, Transform(align=(0.95, 0.04))
        else:
            # Mode normal (accès au menu des applications du Superphone)
            imagebutton:
                idle Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110))
                hover Transform("assets/ui/phone_icon_green.webp", xysize=(120, 120))
                action Show("ch3_superphone_screen")
                at phone_idle, Transform(align=(0.95, 0.04))
    else:
        # Version grisée & non-cliquable pendant dialogues, choix, activités et exercices
        add Transform("assets/ui/phone_icon_green.webp", xysize=(110, 110), matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.15)) at Transform(align=(0.95, 0.04))

# ============================================
# POINT & CLICK - CHAMBRE JOUR
# ============================================

transform radio_playing_bounce:
    yoffset 0
    ease 0.1 yoffset -2
    ease 0.1 yoffset 0
    repeat

screen ch2_room_clicks():
    zorder 50
    
    # Bouton transparent superposé exactement sur la radio du décor
    imagebutton:
        # L'image de base (invisible ou semi-transparente) ou juste l'image d'origine
        idle "assets/Chapitre 02/room_day/radio_room_day.webp"
        # Action au clic
        action Return("radio")
        # Masque parfait basé sur les pixels non-transparents de l'image
        focus_mask True
        # On peut soit laisser l'image à sa position naturelle si elle fait 1920x1080
        # soit l'aligner si elle est découpée
        # Je suppose qu'elle a les mêmes dimensions que le background (1920x1080)
        xalign 0.5 yalign 0.5


# ============================================
# EXERCICE ALGO - BAGDAD
# ============================================

screen ch2_bagdad_puzzle_screen():
    zorder 100
    
    text "Sélectionne les bonnes conditions pour recharger\nla machine à voyager dans le temps." xalign 0.5 ypos 150:
        size 26 color "#F9A31A" bold True text_align 0.5

        
    frame:
        xalign 0.5
        ypos 280
        xsize 800
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)
        padding (25, 20)
        
        vbox:
            spacing 15
            xfill True
            
            # Barre de titre type console
            hbox:
                spacing 8
                text "●" size 18 color "#FF5F56"
                text "●" size 18 color "#FFBD2E"
                text "●" size 18 color "#27C93F"
                
                null width 10
                text "Console de recharge temporelle" size 16 color "#888888" yalign 0.5
            
            # Ligne de séparation
            frame:
                background "#333333"
                xfill True
                ysize 2
            
            # Bloc de code
            vbox:
                spacing 4
                xalign 0.05
                
                text "gigawatts = 0" color "#ABB2BF" size 24
                
                hbox:
                    spacing 5
                    if bagdad_h1.startswith("___"):
                        fixed:
                            xysize (120, 28)
                            yalign 0.5
                            add Solid("#C678DD") size (120, 3) pos (0, 0)
                            add Solid("#C678DD") size (120, 3) pos (0, 25)
                            add Solid("#C678DD") size (3, 28) pos (0, 0)
                            add Solid("#C678DD") size (3, 28) pos (117, 0)
                    else:
                        text "{color=#C678DD}[bagdad_h1]{/color}" size 24 bold True
                    text "(gigawatts < 2)" color "#ABB2BF" size 24
                
                text "    gigawatts = gigawatts + 0,5" color "#ABB2BF" size 24
                text "    AFFICHER \"Chargement en cours\"" color "#98C379" size 24
                
                if bagdad_h2.startswith("___"):
                    fixed:
                        xysize (120, 28)
                        add Solid("#61AFEF") size (120, 3) pos (0, 0)
                        add Solid("#61AFEF") size (120, 3) pos (0, 25)
                        add Solid("#61AFEF") size (3, 28) pos (0, 0)
                        add Solid("#61AFEF") size (3, 28) pos (117, 0)
                else:
                    text "{color=#61AFEF}[bagdad_h2]{/color}" size 24 bold True

                text "AFFICHER \"Chargement terminé\"" color "#98C379" size 24

            
            # Ligne de séparation
            frame:
                background "#333333"
                xfill True
                ysize 2
                
            # Blocs en vrac (2 colonnes)
            hbox:
                xalign 0.5
                spacing 40
                
                # Colonne 1 : Blocs pour le Trou 1 (TANT QUE)
                vbox:
                    spacing 8
                    for b in ["SI", "TANT QUE", "AFFICHER"]:
                        $ is_selected = (bagdad_h1 == b)
                        $ border_c = "#C678DD" if is_selected else "#252526"
                        $ inner_bg = "#2c2c2c" if is_selected else "#1e1e1e"
                        button:
                            xsize 190
                            ysize 44
                            background border_c
                            action SetVariable("bagdad_h1", b)
                            
                            frame:
                                background inner_bg
                                xfill True
                                yfill True
                                padding (5, 5)
                                
                                text b:
                                    size 18
                                    bold True
                                    color "#C678DD"
                                    xalign 0.5
                                    yalign 0.5
                                    
                # Colonne 2 : Blocs pour le Trou 2 (FIN TANT QUE)
                vbox:
                    spacing 8
                    for b in ["FIN SI", "FIN TANT QUE", "FIN AFFICHER"]:
                        $ is_selected = (bagdad_h2 == b)
                        $ border_c = "#61AFEF" if is_selected else "#252526"
                        $ inner_bg = "#2c2c2c" if is_selected else "#1e1e1e"
                        button:
                            xsize 190
                            ysize 44
                            background border_c
                            action SetVariable("bagdad_h2", b)
                            
                            frame:
                                background inner_bg
                                xfill True
                                yfill True
                                padding (5, 5)
                                
                                text b:
                                    size 18
                                    bold True
                                    color "#61AFEF"
                                    xalign 0.5
                                    yalign 0.5
                                    
            # Boutons d'action
            null height 10
            hbox:
                xalign 0.5
                spacing 20
                textbutton "Recommencer" action [SetVariable("bagdad_h1", "___ 1 ___"), SetVariable("bagdad_h2", "___ 2 ___")] style "ch2_reset_button"

                
                if not bagdad_h1.startswith("___") and not bagdad_h2.startswith("___"):
                    textbutton "Valider l'algorithme" action Return("validate") style "ch2_action_button"

# ============================================
# EXERCICE ALGO - ADA (MACHINE ANALYTIQUE)
# ============================================

init python:
    ada_choice_starts = {
        "si": (600, 600), "tant que": (600, 660), "afficher": (600, 720),
        "==": (850, 600), ">": (850, 660), ">=": (850, 720), "<": (850, 780),
        "sinon": (1100, 600), "et": (1100, 660), "fin": (1100, 720)
    }

    def ada_drag_placed(drags, drop):
        if not drop:
            if drags[0].drag_name in ada_choice_starts:
                x, y = ada_choice_starts[drags[0].drag_name]
                drags[0].snap(x, y, 0.1)
            return
        
        valid = False
        if drop.drag_name == "trou1" and drags[0].drag_name in ["si", "tant que", "afficher"]:
            store.ada_h1 = drags[0].drag_name
            valid = True
        elif drop.drag_name == "trou2" and drags[0].drag_name in ["==", ">", ">=", "<"]:
            store.ada_h2 = drags[0].drag_name
            valid = True
        elif drop.drag_name == "trou3" and drags[0].drag_name in ["sinon", "et", "fin"]:
            store.ada_h3 = drags[0].drag_name
            valid = True
            
        if valid:
            return True # redraws screen
        else:
            if drags[0].drag_name in ada_choice_starts:
                x, y = ada_choice_starts[drags[0].drag_name]
                drags[0].snap(x, y, 0.1)
            return

screen ch2_ada_puzzle_screen():
    zorder 100
    
    vbox:
        align (0.5, 0.5)
        spacing 40
        
        text "Sélectionne les bonnes conditions pour chaque instruction\nafin de faire fonctionner la machine analytique.":
            xalign 0.5
            size 26 color "#F9A31A" bold True text_align 0.5

            
        frame:
            xalign 0.5
            xsize 800
            background Frame("assets/ui/popup_bg_generic.png", 25, 25)
            padding (25, 20)
            
            vbox:
                spacing 15
                xfill True
                
                # Barre de titre type console
                hbox:
                    spacing 8
                    text "●" size 18 color "#FF5F56"
                    text "●" size 18 color "#FFBD2E"
                    text "●" size 18 color "#27C93F"
                    
                    null width 10
                    text "Console - Machine Analytique" size 16 color "#888888" yalign 0.5
                
                # Ligne de séparation
                frame:
                    background "#333333"
                    xfill True
                    ysize 2
                
                # Bloc de code
                vbox:
                    spacing 4
                    xalign 0.05
                    
                    hbox:
                        spacing 10
                        
                        if ada_h1.startswith("___"):
                            fixed:
                                xysize (120, 28)
                                yalign 0.5
                                add Solid("#C678DD") size (120, 3) pos (0, 0)
                                add Solid("#C678DD") size (120, 3) pos (0, 25)
                                add Solid("#C678DD") size (3, 28) pos (0, 0)
                                add Solid("#C678DD") size (3, 28) pos (117, 0)
                        else:
                            text "{color=#C678DD}[ada_h1]{/color}" size 24 bold True
                            
                        text "(trou" color "#ABB2BF" size 24
                        
                        if ada_h2.startswith("___"):
                            fixed:
                                xysize (120, 28)
                                yalign 0.5
                                add Solid("#56B6C2") size (120, 3) pos (0, 0)
                                add Solid("#56B6C2") size (120, 3) pos (0, 25)
                                add Solid("#56B6C2") size (3, 28) pos (0, 0)
                                add Solid("#56B6C2") size (3, 28) pos (117, 0)
                        else:
                            text "{color=#56B6C2}[ada_h2]{/color}" size 24 bold True
                            
                        text "vrai)" color "#ABB2BF" size 24
                        
                    text "    AFFICHER" color "#61AFEF" size 24 bold True
                    text "    \"activer la machine\"" color "#98C379" size 24
                    
                    null height 10
                    
                    if ada_h3.startswith("___"):
                        fixed:
                            xysize (120, 28)
                            add Solid("#E06C75") size (120, 3) pos (0, 0)
                            add Solid("#E06C75") size (120, 3) pos (0, 25)
                            add Solid("#E06C75") size (3, 28) pos (0, 0)
                            add Solid("#E06C75") size (3, 28) pos (117, 0)
                    else:
                        text "{color=#E06C75}[ada_h3]{/color}" size 24 bold True
                        
                    text "    AFFICHER" color "#61AFEF" size 24 bold True
                    text "    \"Pas de trou\"" color "#98C379" size 24
                
                # Ligne de séparation
                frame:
                    background "#333333"
                    xfill True
                    ysize 2
                    
                # Blocs en vrac
                hbox:
                    xalign 0.5
                    spacing 30
                    
                    # Colonne 1
                    vbox:
                        spacing 8
                        for b in ["si", "tant que", "afficher"]:
                            $ is_selected = (ada_h1 == b)
                            $ border_c = "#C678DD" if is_selected else "#252526"
                            $ inner_bg = "#2c2c2c" if is_selected else "#1e1e1e"
                            button:
                                xsize 180
                                ysize 44
                                background border_c
                                action SetVariable("ada_h1", b)
                                
                                frame:
                                    background inner_bg
                                    xfill True
                                    yfill True
                                    padding (5, 5)
                                    text b size 18 bold True color "#C678DD" xalign 0.5 yalign 0.5
                                    
                    # Colonne 2
                    vbox:
                        spacing 8
                        for b in ["==", ">", "<"]:
                            $ is_selected = (ada_h2 == b)
                            $ border_c = "#56B6C2" if is_selected else "#252526"
                            $ inner_bg = "#2c2c2c" if is_selected else "#1e1e1e"
                            button:
                                xsize 180
                                ysize 44
                                background border_c
                                action SetVariable("ada_h2", b)
                                
                                frame:
                                    background inner_bg
                                    xfill True
                                    yfill True
                                    padding (5, 5)
                                    text b size 18 bold True color "#56B6C2" xalign 0.5 yalign 0.5
                                    
                    # Colonne 3
                    vbox:
                        spacing 8
                        for b in ["sinon", "et", "fin"]:
                            $ is_selected = (ada_h3 == b)
                            $ border_c = "#E06C75" if is_selected else "#252526"
                            $ inner_bg = "#2c2c2c" if is_selected else "#1e1e1e"
                            button:
                                xsize 180
                                ysize 44
                                background border_c
                                action SetVariable("ada_h3", b)
                                
                                frame:
                                    background inner_bg
                                    xfill True
                                    yfill True
                                    padding (5, 5)
                                    text b size 18 bold True color "#E06C75" xalign 0.5 yalign 0.5
                
                # Boutons d'action
                null height 10
                hbox:
                    xalign 0.5
                    spacing 20
                    textbutton "Recommencer" action [SetVariable("ada_h1", "___ 1 ___"), SetVariable("ada_h2", "___ 2 ___"), SetVariable("ada_h3", "___ 3 ___")] style "ch2_reset_button"

                    
                    if not ada_h1.startswith("___") and not ada_h2.startswith("___") and not ada_h3.startswith("___"):
                        textbutton "Valider l'algorithme" action Return("validate") style "ch2_action_button"

# ============================================
# TRANSITION CUISINE (TABLE VIDE) VERS CHAMBRE
# ============================================
transform gentle_arrow_fade:
    linear 1.8 alpha 0.35
    linear 1.8 alpha 1.0
    repeat

screen ch2_kitchen_transition_screen():
    modal True
    
    # Flèche blanche à gauche avec effet fondu très doux
    imagebutton:
        idle Transform("assets/ui/icon_directional_white_arrow.png", zoom=0.76)
        hover Transform("assets/ui/icon_directional_white_arrow.png", zoom=0.76, matrixcolor=BrightnessMatrix(0.25))
        xpos 20
        yalign 0.5
        at gentle_arrow_fade
        action Return("go_to_bedroom")



