# ---------- VARIABLES D'ÉTAT CHAPITRE 1 ----------
default player_name = "Étudiant·e"

init python:
    renpy.music.register_channel("ambient", mixer="sfx", loop=True)

default ch1_phone_done = False
default ch1_pc_done = False
default ch1_radio_done = False
default ch1_netflix_done = False

# ---------- PERSONNAGES ----------
define p = Character("Professeur")
define e = Character("[player_name]", what_prefix="(", what_suffix=")")
define n = Character("[player_name]")
define c = Character("Camarade")
define v = Character(None)  # voix hors-champ, sans nom

# ---------- BACKGROUNDS ----------
# Les images originales sont en 3668x2065, on les redimensionne à 1920x1080

# Classroom backgrounds (Chapitre 01/1_Classe)
image bg classroom = Transform("assets/Chapitre 01/1_Classe/Background/bg_classroom_with_pc_and_phone.png", size=(1920, 1080))
image bg classroom_empty = Transform("assets/Chapitre 01/1_Classe/Background/bg_classroom_withou_pc_and_phone.png", size=(1920, 1080))
image bg classroom_shadow = Transform("assets/Chapitre 01/1_Classe/Background/bg_classroom_with_pc_and_phone_shadow .png", size=(1920, 1080))

# Metro backgrounds et overlays (Chapitre 01/2_Métro)
# Background complet avec main et barre
image bg metro = Transform("assets/Chapitre 01/2_Métro/vs_métro_hand_barre.png", size=(1920, 1080))
# Background sans main ni barre (pour superposer les éléments séparément)
image bg metro_empty = Transform("assets/Chapitre 01/2_Métro/vs_métro_without_hand_barre.png", size=(1920, 1080))
# Éléments séparés pour animation
image metro_barre = Transform("assets/Chapitre 01/2_Métro/vs_métro_barre.png", zoom=0.52)
image metro_hand = Transform("assets/Chapitre 01/2_Métro/vs_métro_hand.png", zoom=0.52)

# Animation de tremblement du métro (appliqué au background)
transform metro_shake:
    xoffset 0 yoffset 0
    linear 0.05 xoffset 3 yoffset 1
    linear 0.05 xoffset -2 yoffset 2
    linear 0.05 xoffset 1 yoffset -1
    linear 0.05 xoffset -3 yoffset 0
    linear 0.05 xoffset 2 yoffset 1
    linear 0.05 xoffset 0 yoffset -2
    repeat

# Tremblement plus prononcé pour la main/barre
transform hand_shake:
    xoffset 0 yoffset 0
    linear 0.04 xoffset 4 yoffset 2
    linear 0.04 xoffset -3 yoffset 3
    linear 0.04 xoffset 2 yoffset -2
    linear 0.04 xoffset -4 yoffset 1
    linear 0.04 xoffset 3 yoffset 2
    linear 0.04 xoffset 0 yoffset -3
    repeat

# Position de la main sur la barre
transform metro_hand_position:
    xalign 0.5
    yalign 0.3

# Room backgrounds (Chapitre 01/3_Chambre)
image bg room_night = Transform("assets/Chapitre 01/3_Chambre/BACKGROUND/vs_room_night_v01.png", size=(1920, 1080))
image bg room_night_v02 = Transform("assets/Chapitre 01/3_Chambre/BACKGROUND/vs_room_night_v02.png", size=(1920, 1080))
image bg room_day = Transform("assets/Chapitre 01/3_Chambre/BACKGROUND/vs_room_v06.png", size=(1920, 1080))

# ---------- BEDROOM INTERACTIVE OBJECTS ----------

# Radio/Hi-Fi - veille (animation alternante)
image radio_veille:
    Transform("assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v11.png", zoom=0.52)
    pause 0.8
    Transform("assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v12.png", zoom=0.52)
    pause 0.8
    repeat

# Radio veille avec effet hover brightness (animation alternante)
image radio_veille_hover:
    Transform("assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v11.png", zoom=0.52)
    matrixcolor BrightnessMatrix(0.25)
    pause 0.8
    Transform("assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v12.png", zoom=0.52)
    matrixcolor BrightnessMatrix(0.25)
    pause 0.8
    repeat

# PC chambre - veille (animation alternante)
image pc_chambre_veille:
    Transform("assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_010.png", zoom=0.52)
    pause 0.6
    Transform("assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_011.png", zoom=0.52)
    pause 0.6
    repeat

# PC chambre veille avec effet hover brightness (animation alternante)
image pc_chambre_veille_hover:
    Transform("assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_010.png", zoom=0.52)
    matrixcolor BrightnessMatrix(0.25)
    pause 0.6
    Transform("assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_011.png", zoom=0.52)
    matrixcolor BrightnessMatrix(0.25)
    pause 0.6
    repeat

# Positions pour les objets de la chambre (synchronisées avec ch1_screens.rpy)
transform radio_position:
    xalign 0.62
    yalign 0.35
    zoom 0.55    # ← Ajuste cette valeur (0.5 = moitié, 0.3 = plus petit, 1.0 = taille normale)

transform pc_chambre_position:
    # Utiliser xpos/ypos pour un positionnement précis en pixels
    # (évite le décalage dû aux espaces transparents dans les images)
    xpos -750    # ← Ajuste cette valeur (négatif = plus à gauche)
    ypos -500     # ← Ajuste cette valeur (plus petit = plus haut)

# Plafond (Chapitre 01/4_Plafond)
image bg plafond = Transform("assets/Chapitre 01/4_Plafond/vs_plafond_v03.png", size=(1920, 1080))
image bg plafond_zoom = Transform("assets/Chapitre 01/4_Plafond/vs_plafond_v04.png", size=(1920, 1080))

# ---------- CLASSROOM INTERACTIVE OBJECTS ----------

# Phone - static states
image phone_off = "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_off_for_table.png"
image phone_on = "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_on_for_table.png"

# Phone - animation clignotante pour attirer l'œil (alterne on/off) - RALENTIE
image phone_blink:
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_off_for_table.png"
    pause 2.5
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_on_for_table.png"
    pause 1.5
    repeat

# Phone hover (brightness effect)
image phone_off_hover:
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_off_for_table.png"
    matrixcolor BrightnessMatrix(0.25)

# Phone blink hover
image phone_blink_hover:
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_off_for_table.png"
    matrixcolor BrightnessMatrix(0.25)
    pause 1.5
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_on_for_table.png"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.8
    repeat

# PC - static states
image pc_veille = "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc.png"
image pc_led = "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc_led.png"

# PC - animation LED clignotante
image pc_led_blink:
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc.png"
    pause 0.8
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc_led.png"
    pause 0.4
    repeat

# PC hover (brightness effect)
image pc_veille_hover:
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc.png"
    matrixcolor BrightnessMatrix(0.25)

# PC LED blink hover
image pc_led_blink_hover:
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc.png"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.8
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc_led.png"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.4
    repeat

# ---------- CLASSROOM ANIMATIONS ----------
# Les animations complètes (552 + 514 frames) sont dans ch1_animations.rpy

# Positions for animations (doivent correspondre aux positions dans ch1_screens.rpy)
transform phone_position:
    xalign 0.38 
    yalign 0.85
    zoom 0.5
    
transform pc_position:
    xalign 0.60 
    yalign 0.76    # Plus bas (était 0.72)
    zoom 0.55      # Un peu plus grand (était 0.55)

########################
# Prof – sprites & anim
########################

# Sprites bruts
image prof neutre1   = "assets/characters/prof/prof_neutre1.png"
image prof neutre2   = "assets/characters/prof/prof_neutre2.png"
image prof neutre3   = "assets/characters/prof/prof_neutre3.png"

image prof frustre1  = "assets/characters/prof/prof_frustre1.png"
image prof frustre2  = "assets/characters/prof/prof_frustre2.png"
image prof frustre3  = "assets/characters/prof/prof_frustre3.png"

image prof enerve1   = "assets/characters/prof/prof_enerve.png"
image prof enerve2   = "assets/characters/prof/prof_enerve_2.png"

# Camarade (Friend)
image c = "assets/characters/friend_f/amie_F_neutre1.png"

# Animation "parle" pour la camarade (mouvement de lèvres + léger tremblement)
image c talk:
    "assets/characters/friend_f/amie_F_neutre1.png"
    xoffset 0 yoffset 0
    pause 0.12
    "assets/characters/friend_f/amie_F_neutre2.png"
    xoffset 1 yoffset 1
    pause 0.12
    "assets/characters/friend_f/amie_F_neutre3.png"
    xoffset -1 yoffset 0
    pause 0.12
    "assets/characters/friend_f/amie_F_neutre2.png"
    xoffset 0 yoffset -1
    pause 0.12
    repeat

# Poses « idle » (bouche fermée)
image prof neutral_idle     = "assets/characters/prof/prof_neutre2.png"
image prof frustrated_idle  = "assets/characters/prof/prof_frustre2.png"
image prof angry_idle       = "assets/characters/prof/prof_enerve.png"

# Animations « parle » (mouvement de lèvres)
image prof neutral_talk:
    "assets/characters/prof/prof_neutre1.png"
    pause 0.12
    "assets/characters/prof/prof_neutre2.png"
    pause 0.12
    "assets/characters/prof/prof_neutre3.png"
    pause 0.12
    repeat

image prof frustrated_talk:
    "assets/characters/prof/prof_frustre1.png"
    pause 0.12
    "assets/characters/prof/prof_frustre2.png"
    pause 0.12
    "assets/characters/prof/prof_frustre3.png"
    pause 0.12
    repeat

image prof angry_talk:
    "assets/characters/prof/prof_enerve.png"
    pause 0.12
    "assets/characters/prof/prof_enerve_2.png"
    pause 0.12
    repeat

# Positions du prof
transform prof_right:
    xalign 0.80
    yalign 1.0
    zoom 0.65

transform prof_center_close:
    xalign 0.5
    yalign 1.0
    zoom 0.65

transform prof_desk:
    xalign 0.42 # Slightly to the left or center for desk
    yalign 0.42
    zoom 0.14

transform prof_angry_zoom:
    xalign 0.5
    yalign 0.1
    zoom 1.2
    yoffset 100 # Slight offset to keep face visible if too big

transform screenshake:
    xalign 0.5 yalign 0.5
    linear 0.05 xoffset 16
    linear 0.05 xoffset -16
    repeat 10

transform closeup_center:
    xalign 0.5
    yalign 0.5
    zoom 1.1

transform metro_right:
    xalign 0.001
    yalign 0.9
    zoom 0.75
    xzoom -1.0

image eyelids = Solid("#000")
transform close_eyes:
    alpha 0.0
    linear 0.6 alpha 1.0

# Drowsiness frames (from most open to fully closed)
image blink_00 = "assets/backgrounds/blink_00.png"
image blink_01 = "assets/backgrounds/blink_01.png"
image blink_02 = "assets/backgrounds/blink_02.png"
image blink_03 = "assets/backgrounds/blink_03.png"
image blink_04 = "assets/backgrounds/blink_04.png"
image blink_05 = "assets/backgrounds/blink_05_closed.png"

# Transform for eyelid overlay (covers the whole screen)
transform eyelid_overlay:
    xalign 0.5
    yalign 0.5

# Animation: Fermeture progressive des yeux (ATL)
image eyes_closing_anim:
    "assets/backgrounds/blink_01.png" with Dissolve(0.1)
    pause 0.1
    "assets/backgrounds/blink_02.png" with Dissolve(0.1)
    pause 0.1
    "assets/backgrounds/blink_03.png" with Dissolve(0.2)
    pause 0.2
    "assets/backgrounds/blink_04.png" with Dissolve(0.2)
    pause 0.3
    "assets/backgrounds/blink_05_closed.png" with Dissolve(0.5)
    # Reste sur l'image de fin (noir/fermé)


# ---------- AUDIO : MUSIQUES & SFX ----------
# game/soundtracks/sound_effects/...
define audio.classroom1 = "assets/soundtracks/sound_effects/classroom_discussion.ogg"
define audio.classroom2 = "assets/soundtracks/sound_effects/classrom-discussion-2.ogg"

define audio.conflict = "assets/soundtracks/soundtrack_conflict.ogg"
define audio.conflict_loop = "assets/soundtracks/soundtrack_conflict-repeat.ogg"

define audio.metro = "assets/soundtracks/sound_effects/metro.ogg"
define audio.metro_stop = "assets/soundtracks/sound_effects/metro_stop.ogg"

define audio.empty_flat = "assets/soundtracks/sound_effects/empty_flat.ogg"

define audio.lullaby = "assets/soundtracks/soundtrack_lullaby.ogg"

define audio.menu_music = "assets/soundtracks/soundtrack_menu.ogg"

# game/soundtracks/radio/...
define audio.radio_tuning = "assets/soundtracks/radio/tuning-radio-7150.mp3"

define audio.door_slam = "assets/soundtracks/sound_effects/door_slam.ogg"

# Plus tard : voices dans game/voices/...
