# ---------- VARIABLES D'ÉTAT CHAPITRE 1 ----------
default player_name = "Étudiant·e"

init python:
    renpy.music.register_channel("ambient", mixer="sfx", loop=True)
    
    # Variable pour suivre l'état de l'animation vocale
    _voice_playing = False
    
    # Callback pour arrêter l'animation des lèvres quand le dialogue se termine
    def stop_talking_callback(event, interact=True, **kwargs):
        global _voice_playing
        
        if event == "show":
            # Au début du dialogue, vérifier si une voix joue
            _voice_playing = renpy.sound.is_playing(channel="voice")
            
        if event == "slow_done":
            # Quand le texte a fini de s'afficher, on vérifie périodiquement si la voix est finie
            pass
            
        if event == "end":
            # Quand le dialogue se termine (clic ou voice finie), arrêter l'animation
            _stop_talking_animation()
    
    def _stop_talking_animation():
        """Arrête l'animation de parole et affiche le sprite idle correspondant"""
        if renpy.showing("prof neutral_talk"):
            renpy.hide("prof neutral_talk")
            renpy.show("prof neutral_idle", at_list=[prof_desk])
        elif renpy.showing("prof angry_talk"):
            renpy.hide("prof angry_talk") 
            renpy.show("prof angry_idle", at_list=[prof_angry_zoom], zorder=100)
        elif renpy.showing("prof frustrated_talk"):
            renpy.hide("prof frustrated_talk")
            renpy.show("prof frustrated_idle", at_list=[prof_desk])
        if renpy.showing("c talk"):
            renpy.hide("c talk")
            renpy.show("c", at_list=[metro_right])
    
    # DynamicDisplayable pour les animations de parole synchronisées avec la voix
    def voice_synced_talk(talk_images, idle_image, frame_time=0.12):
        """
        Crée un DynamicDisplayable qui affiche l'animation quand la voix joue,
        et le sprite idle quand la voix s'arrête.
        
        talk_images: liste des images pour l'animation de parole
        idle_image: image à afficher quand la voix s'arrête
        frame_time: durée de chaque frame
        """
        def _displayable(st, at):
            if renpy.sound.is_playing(channel="voice"):
                # Animation en cours - calculer quelle frame afficher
                frame_index = int(st / frame_time) % len(talk_images)
                return (talk_images[frame_index], frame_time)
            else:
                # Voix terminée - afficher idle
                return (idle_image, None)
        return DynamicDisplayable(_displayable)

default ch1_phone_done = False
default ch1_pc_done = False
default ch1_radio_done = False
default ch1_netflix_done = False

# ---------- PERSONNAGES ----------
define p = Character("Professeur", callback=stop_talking_callback)
define e = Character("[player_name]", what_prefix="(", what_suffix=")")
define n = Character("[player_name]")
define c = Character("Camarade", callback=stop_talking_callback)
define v = Character("Une voix")  # voix hors-champ

# ---------- BACKGROUNDS ----------
# Les images originales sont en 3668x2065, on les redimensionne à 1920x1080

# Menu background (intro screen)
image bgMenu = Movie(play="assets/videos/menu_mindventure_light.webm", loop=True)

# Classroom backgrounds (Chapitre 01/1_Classe)
image bg classroom = Transform("assets/Chapitre 01/1_Classe/Background/bg_classroom_with_pc_and_phone.webp", size=(1920, 1080))
image bg classroom_empty = Transform("assets/Chapitre 01/1_Classe/Background/bg_classroom_withou_pc_and_phone.webp", size=(1920, 1080))
image bg classroom_shadow = Transform("assets/Chapitre 01/1_Classe/Background/bg_classroom_with_pc_and_phone_shadow .webp", size=(1920, 1080))

# Metro backgrounds et overlays (Chapitre 01/2_Métro)
# Background complet avec main et barre
image bg metro = Transform("assets/Chapitre 01/2_Métro/vs_métro_hand_barre.webp", size=(1920, 1080))
# Background sans main ni barre (pour superposer les éléments séparément)
image bg metro_empty = Transform("assets/Chapitre 01/2_Métro/vs_métro_without_hand_barre.webp", size=(1920, 1080))
# Éléments séparés pour animation
image metro_barre = Transform("assets/Chapitre 01/2_Métro/vs_métro_barre.webp", zoom=0.52)
image metro_hand = Transform("assets/Chapitre 01/2_Métro/vs_métro_hand.webp", zoom=0.52)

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
image bg room_night = Transform("assets/Chapitre 01/3_Chambre/BACKGROUND/vs_room_night_v01.webp", size=(1920, 1080))
image bg room_night_v02 = Transform("assets/Chapitre 01/3_Chambre/BACKGROUND/vs_room_night_v02.webp", size=(1920, 1080))
image bg room_day = Transform("assets/Chapitre 01/3_Chambre/BACKGROUND/vs_room_night_v02.webp", size=(1920, 1080))


# ---------- BEDROOM INTERACTIVE OBJECTS ----------

# Images statiques (non-animées) pour le fond
image radio_static = Transform("assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v11.webp")
image pc_chambre_static = Transform("assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_011.webp")

# Radio/Hi-Fi - veille (animation alternante)
image radio_veille:
    "assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v11.webp"
    pause 0.8
    "assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v12.webp"
    pause 0.8
    repeat

# Radio veille avec effet hover brightness (animation alternante)
image radio_veille_hover:
    "assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v11.webp"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.8
    "assets/Chapitre 01/3_Chambre/ANIMATION/Chaîne Hifi_chambre/veille/vs_room_night_v12.webp"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.8
    repeat

# PC chambre - veille (animation alternante)
image pc_chambre_veille:
    "assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_010.webp"
    pause 0.6
    "assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_011.webp"
    pause 0.6
    repeat

# PC chambre veille avec effet hover brightness (animation alternante)
image pc_chambre_veille_hover:
    "assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_010.webp"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.6
    "assets/Chapitre 01/3_Chambre/ANIMATION/PC_chambre/Veille/pc_veille_011.webp"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.6
    repeat

# Positions pour les objets de la chambre (synchronisées avec ch1_screens.rpy)
transform radio_position:
    # L'image est maintenant en 1920x1080, on l'affiche centrée
    xalign 0.5
    yalign 0.5
    zoom 1.0

transform pc_chambre_position:
    xalign 0.5
    yalign 0.5
    zoom 1.0

# Plafond (Chapitre 01/4_Plafond)
image bg plafond = Transform("assets/Chapitre 01/4_Plafond/vs_plafond_v03.webp", size=(1920, 1080))
image bg plafond_zoom = Transform("assets/Chapitre 01/4_Plafond/vs_plafond_v04.webp", size=(1920, 1080))

# ---------- CLASSROOM INTERACTIVE OBJECTS ----------

# Phone - static states
image phone_off = "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_off_for_table.webp"
image phone_on = "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_on_for_table.webp"

# Phone - animation clignotante pour attirer l'œil (alterne on/off) - RALENTIE
image phone_blink:
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_off_for_table.webp"
    pause 2.5
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_on_for_table.webp"
    pause 1.5
    repeat

# Phone hover (brightness effect)
image phone_off_hover:
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_off_for_table.webp"
    matrixcolor BrightnessMatrix(0.25)

# Phone blink hover
image phone_blink_hover:
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_off_for_table.webp"
    matrixcolor BrightnessMatrix(0.25)
    pause 1.5
    "assets/Chapitre 01/1_Classe/Animation/classe_Portable/portable-table/phone_on_for_table.webp"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.8
    repeat

# PC - static states
image pc_veille = "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc.webp"
image pc_led = "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc_led.webp"

# PC - animation LED clignotante
image pc_led_blink:
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc.webp"
    pause 0.8
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc_led.webp"
    pause 0.4
    repeat

# PC hover (brightness effect)
image pc_veille_hover:
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc.webp"
    matrixcolor BrightnessMatrix(0.25)

# PC LED blink hover
image pc_led_blink_hover:
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc.webp"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.8
    "assets/Chapitre 01/1_Classe/Animation/classe_PC/pc_veille/pc_led.webp"
    matrixcolor BrightnessMatrix(0.25)
    pause 0.4
    repeat

# ---------- CLASSROOM ANIMATIONS ----------
# Les animations complètes (552 + 514 frames) sont dans ch1_animations.rpy

# Positions for animations (synchronisées avec ch1_screens.rpy)
transform phone_position:
    xalign 0.5
    yalign 0.5
    zoom 1.0
    
transform pc_position:
    xalign 0.5
    yalign 0.5
    zoom 1.0

########################
# Prof – sprites & anim
########################

# Sprites bruts
image prof neutre1   = "assets/characters/prof/prof_neutre1.webp"
image prof neutre2   = "assets/characters/prof/prof_neutre2.webp"
image prof neutre3   = "assets/characters/prof/prof_neutre3.webp"

image prof frustre1  = "assets/characters/prof/prof_frustre1.webp"
image prof frustre2  = "assets/characters/prof/prof_frustre2.webp"
image prof frustre3  = "assets/characters/prof/prof_frustre3.webp"

image prof enerve1   = "assets/characters/prof/prof_enerve.webp"
image prof enerve2   = "assets/characters/prof/prof_enerve_2.webp"

# Camarade (Friend)
image c = "assets/characters/friend_f/amie_F_neutre1.webp"

# Animation "parle" synchronisée avec la voix (s'arrête quand l'audio termine)
image c talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/friend_f/amie_F_neutre1.webp",
        "assets/characters/friend_f/amie_F_neutre2.webp",
        "assets/characters/friend_f/amie_F_neutre3.webp",
        "assets/characters/friend_f/amie_F_neutre2.webp"][int(st / 0.12) % 4],
        0.12
    ) if renpy.sound.is_playing(channel="voice") else (
        "assets/characters/friend_f/amie_F_neutre1.webp",
        0.1
    )
)

# Animation "parle" synchronisée avec la voix (s'arrête quand l'audio termine)
image c f_talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/friend_f/amie_F_frustree1.webp",
        "assets/characters/friend_f/amie_F_frustree2.webp",
        "assets/characters/friend_f/amie_F_frustree3.webp",
        "assets/characters/friend_f/amie_F_frustree2.webp"][int(st / 0.12) % 4],
        0.12
    ) if renpy.sound.is_playing(channel="voice") else (
        "assets/characters/friend_f/amie_F_frustree1.webp",
        0.1
    )
)

# Poses « idle » (bouche fermée)
image prof neutral_idle     = "assets/characters/prof/prof_neutre2.webp"
image prof frustrated_idle  = "assets/characters/prof/prof_frustre2.webp"
image prof angry_idle       = "assets/characters/prof/prof_enerve.webp"

# Animations « parle » synchronisées avec la voix (s'arrêtent quand l'audio termine)
# Utilise DynamicDisplayable pour vérifier en temps réel si la voix joue

image prof neutral_talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/prof/prof_neutre1.webp",
        "assets/characters/prof/prof_neutre2.webp",
        "assets/characters/prof/prof_neutre3.webp"][int(st / 0.12) % 3],
        0.12
    ) if renpy.sound.is_playing(channel="voice") else (
        "assets/characters/prof/prof_neutre2.webp",
        0.1
    )
)

image prof frustrated_talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/prof/prof_frustre1.webp",
        "assets/characters/prof/prof_frustre2.webp",
        "assets/characters/prof/prof_frustre3.webp"][int(st / 0.12) % 3],
        0.12
    ) if renpy.sound.is_playing(channel="voice") else (
        "assets/characters/prof/prof_frustre2.webp",
        0.1
    )
)

image prof angry_talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/prof/prof_enerve.webp",
        "assets/characters/prof/prof_enerve_2.webp"][int(st / 0.12) % 2],
        0.12
    ) if renpy.sound.is_playing(channel="voice") else (
        "assets/characters/prof/prof_enerve.webp",
        0.1
    )
)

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
image blink_00 = "assets/backgrounds/blink_00.webp"
image blink_01 = "assets/backgrounds/blink_01.webp"
image blink_02 = "assets/backgrounds/blink_02.webp"
image blink_03 = "assets/backgrounds/blink_03.webp"
image blink_04 = "assets/backgrounds/blink_04.webp"
image blink_05 = "assets/backgrounds/blink_05_closed.webp"

# Transform for eyelid overlay (covers the whole screen)
transform eyelid_overlay:
    xalign 0.5
    yalign 0.5

# Animation: Fermeture progressive des yeux (ATL)
image eyes_closing_anim:
    "assets/backgrounds/blink_01.webp" with Dissolve(0.1)
    pause 0.1
    "assets/backgrounds/blink_02.webp" with Dissolve(0.1)
    pause 0.1
    "assets/backgrounds/blink_03.webp" with Dissolve(0.2)
    pause 0.2
    "assets/backgrounds/blink_04.webp" with Dissolve(0.2)
    pause 0.3
    "assets/backgrounds/blink_05_closed.webp" with Dissolve(0.5)
    # Reste sur l'image de fin (noir/fermé)

# Version lente — scène chambre/plafond
image eyes_closing_anim_slow:
    "assets/backgrounds/blink_01.webp" with Dissolve(0.3)
    pause 0.3
    "assets/backgrounds/blink_02.webp" with Dissolve(0.3)
    pause 0.3
    "assets/backgrounds/blink_03.webp" with Dissolve(0.4)
    pause 0.4
    "assets/backgrounds/blink_04.webp" with Dissolve(0.5)
    pause 0.6
    "assets/backgrounds/blink_05_closed.webp" with Dissolve(1.0)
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

# ---------- UI ICONS ----------
image ui_radio_icon = "assets/ui/radio_icon.webp"
image ui_radio_icon_hover:
    "assets/ui/radio_icon.webp"
    matrixcolor BrightnessMatrix(0.25)

image ui_pc_icon = "assets/ui/pc_icon.webp"
image ui_pc_icon_hover:
    "assets/ui/pc_icon.webp"
    matrixcolor BrightnessMatrix(0.25)

image ui_phone_icon = "assets/ui/phone_icon.webp"
image ui_phone_icon_hover:
    "assets/ui/phone_icon.webp"
    matrixcolor BrightnessMatrix(0.25)
