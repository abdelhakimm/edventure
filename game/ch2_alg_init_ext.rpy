# ============================================
# CHAPITRE 2 – DÉFINITIONS & ANIMATIONS
# ============================================

init python:
    # Score du chapitre 2
    ch2_score = 0

# ---------- PERSONNAGES ----------
define pere = Character("Père", color="#c49a6c")
define soeur = Character("Sœur", color="#e88fa5")
define la_voix = Character("Voix", color="#ff4444")
define ami = Character("Charlotte", color="#66ccff")

# ---------- SPRITES PÈRE ----------
init python:
    renpy.image("pere neutre1", "assets/characters/father/pere_neutre1.webp")
    renpy.image("pere neutre2", "assets/characters/father/pere_neutre2.webp")
    renpy.image("pere neutre3", "assets/characters/father/pere_neutre3.webp")

    renpy.image("pere frustre1", "assets/characters/father/pere_frustre1.webp")
    renpy.image("pere frustre2", "assets/characters/father/pere_frustre2.webp")
    renpy.image("pere frustre3", "assets/characters/father/pere_frustre3.webp")

    # Lip-sync neutre
    renpy.image("pere talk", DynamicDisplayable(
        lambda st, at: (
            ["assets/characters/father/pere_neutre1.webp",
            "assets/characters/father/pere_neutre2.webp",
            "assets/characters/father/pere_neutre3.webp"][int(st / 0.12) % 3],
            0.12
        ) if renpy.sound.is_playing(channel="voice") else (
            "assets/characters/father/pere_neutre1.webp",
            0.1
        )
    ))

    # Lip-sync frustré
    renpy.image("pere frustre talk", DynamicDisplayable(
        lambda st, at: (
            ["assets/characters/father/pere_frustre1.webp",
            "assets/characters/father/pere_frustre2.webp",
            "assets/characters/father/pere_frustre3.webp"][int(st / 0.12) % 3],
            0.12
        ) if renpy.sound.is_playing(channel="voice") else (
            "assets/characters/father/pere_frustre1.webp",
            0.1
        )
    ))

    renpy.image("pere", "assets/characters/father/pere_neutre1.webp")
    renpy.image("pere frustre", "assets/characters/father/pere_frustre1.webp")

# ---------- SPRITES SŒUR ----------
init python:
    renpy.image("soeur neutre1", "assets/characters/sister/soeur_neutre1.webp")
    renpy.image("soeur neutre2", "assets/characters/sister/soeur_neutre2.webp")
    renpy.image("soeur neutre3", "assets/characters/sister/soeur_neutre3.webp")

    renpy.image("soeur amusee1", "assets/characters/sister/soeur_amusee1.webp")
    renpy.image("soeur amusee2", "assets/characters/sister/soeur_amusee2.webp")
    renpy.image("soeur amusee3", "assets/characters/sister/soeur_amusee3.webp")

    renpy.image("soeur frustree1", "assets/characters/sister/soeur_frustree1.webp")
    renpy.image("soeur frustree2", "assets/characters/sister/soeur_frustree2.webp")
    renpy.image("soeur frustree3", "assets/characters/sister/soeur_frustree3.webp")

    # Lip-sync neutre
    renpy.image("soeur talk", DynamicDisplayable(
        lambda st, at: (
            ["assets/characters/sister/soeur_neutre1.webp",
            "assets/characters/sister/soeur_neutre2.webp",
            "assets/characters/sister/soeur_neutre3.webp"][int(st / 0.12) % 3],
            0.12
        ) if renpy.sound.is_playing(channel="voice") else (
            "assets/characters/sister/soeur_neutre1.webp",
            0.1
        )
    ))

    # Lip-sync amusée
    renpy.image("soeur amusee talk", DynamicDisplayable(
        lambda st, at: (
            ["assets/characters/sister/soeur_amusee1.webp",
            "assets/characters/sister/soeur_amusee2.webp",
            "assets/characters/sister/soeur_amusee3.webp"][int(st / 0.12) % 3],
            0.12
        ) if renpy.sound.is_playing(channel="voice") else (
            "assets/characters/sister/soeur_amusee1.webp",
            0.1
        )
    ))

    # Lip-sync frustrée
    renpy.image("soeur frustree talk", DynamicDisplayable(
        lambda st, at: (
            ["assets/characters/sister/soeur_frustree1.webp",
            "assets/characters/sister/soeur_frustree2.webp",
            "assets/characters/sister/soeur_frustree3.webp"][int(st / 0.12) % 3],
            0.12
        ) if renpy.sound.is_playing(channel="voice") else (
            "assets/characters/sister/soeur_frustree1.webp",
            0.1
        )
    ))

    renpy.image("soeur", "assets/characters/sister/soeur_neutre1.webp")
    renpy.image("soeur amusee", "assets/characters/sister/soeur_amusee1.webp")
    renpy.image("soeur frustree", "assets/characters/sister/soeur_frustree1.webp")

# Positions pour la cuisine
transform pere_left:
    xalign 0.1
    yalign 1.0
    zoom 0.55

transform soeur_right:
    xalign 0.9
    yalign 1.0
    zoom 0.55

# ---------- VARIABLES ----------
default ch2_score = 0
default ch2_cafe_essai = 0
default ch2_recette_essai = 0
default ch2_melange_essai = 0
default ch2_cuisson_essai = 0
default ch2_choix_ami = 0  # 0=pas encore, 1=refus, 2=accepte

# Variables recette
default ch2_farine = 0
default ch2_lait = 0
default ch2_oeufs = 0
default ch2_sucre = 0

# Variables mélange
default ch2_grumeaux = 100

# Variables cuisson
default ch2_cuisson_etat = "pas_cuite"  # pas_cuite, doree, brulee

# Variables cafetière : ordre des étapes choisi par le joueur
default ch2_cafe_ordre = []
default ch2_cafe_display = "(aucun)"
default ch2_cafe_slots = {}
default ch2_cafe_placed = {}

# ---------- BACKGROUNDS ----------
image bg_kitchen = "assets/Chapitre 02/kitchen/bg_kitchen.webp"
image bg_kitchen_empty_table = "assets/Chapitre 02/kitchen/kitchen_empty_table.webp"
image bg_cafetiere_zoom = "assets/Chapitre 02/kitchen/cafetierezoom.webp"

image bg_cafetiere_erreur = "assets/Chapitre 02/kitchen/cafetiererrormessage.webp"

# Backgrounds recette - table vide (sans ingrédients) pour superposer les objets
image bg_recette = "assets/Chapitre 02/kitchen/recette_scene/VN_chap2_BG07__a.webp"
# Table avec ingrédients (état final)
image bg_recette_complete = "assets/Chapitre 02/kitchen/recette_scene/VN_chap2_BG07_b.webp"

# ---------- CHAMBRE JOUR ----------
image bg_room_day = "assets/Chapitre 02/room_day/bg_room_day.webp"
image obj_pc_room_day = "assets/Chapitre 02/room_day/pc_room_day.webp"
image obj_radio_room_day_anim:
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00000.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00001.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00002.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00003.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00004.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00005.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00006.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00007.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00008.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00009.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00010.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00011.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00012.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00013.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00014.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00015.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00016.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00017.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00018.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00019.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00020.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00021.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00022.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00023.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00024.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00025.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00026.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00027.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00028.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00029.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00030.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00031.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00032.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00033.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00034.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00035.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00036.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00037.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00038.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00039.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00040.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00041.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00042.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00043.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00044.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00045.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00046.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00047.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00048.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00049.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00050.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00051.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00052.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00053.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00054.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00055.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00056.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00057.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00058.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00059.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00060.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00061.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00062.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00063.png"
    pause 0.05
    "assets/Chapitre 02/room_day/animation_radio/vs_room_day_v_00064.png"
    pause 0.05
    repeat

image obj_radio_room_day = "assets/Chapitre 02/room_day/radio_room_day.webp"

# Objets individuels (overlays transparents 1920x1080)
image obj_fouet = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0000_Layer-Comp-1.webp"
image obj_recipient = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0001_Layer-Comp-2.webp"
image obj_balance = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0002_Layer-Comp-3.webp"
image obj_verre = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0003_Layer-Comp-4.webp"
image obj_sucre = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0004_Layer-Comp-5.webp"
image obj_saladier = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0005_Layer-Comp-6.webp"
image obj_lait = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0006_Layer-Comp-7.webp"
image obj_farine = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0007_Layer-Comp-9.webp"
image obj_oeufs = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0008_Layer-Comp-10.webp"
image obj_etat_lait_20 = "assets/Chapitre 02/kitchen/recette_scene/objets/lait_20.webp"
image obj_etat_lait_40 = "assets/Chapitre 02/kitchen/recette_scene/objets/lait_40.webp"
image obj_etat_lait_60 = "assets/Chapitre 02/kitchen/recette_scene/objets/lait_60.webp"
image obj_etat_lait_80 = "assets/Chapitre 02/kitchen/recette_scene/objets/lait_80.webp"
# Variantes boîte d'œufs : de 5 œufs restants à 0 (vide) — même tag "obj_oeufs" pour remplacement auto
image obj_oeufs 5eggs = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0009_Layer-Comp-11.webp"
image obj_oeufs 4eggs = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0010_Layer-Comp-12.webp"
image obj_oeufs 3eggs = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0011_Layer-Comp-13.webp"
image obj_oeufs 2eggs = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0012_Layer-Comp-14.webp"
image obj_oeufs 1egg = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0013_Layer-Comp-15.webp"
image obj_oeufs 0eggs = "assets/Chapitre 02/kitchen/recette_scene/objets/VN_chap2_BG07__0014_Layer-Comp-16.webp"

# ---------- ANIMATIONS INGRÉDIENTS (superposées sur la table vide) ----------

# Farine : animation de versement (chaque 3e frame)
image anim_farine:
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_001.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_004.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_007.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_010.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_013.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_016.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_019.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_022.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_025.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_028.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_031.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_034.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Farine/farine_Clip_037.webp"
    pause 0.08

# Lait - 1e versement (20cl)
image anim_lait_1:
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_001.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_002.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_003.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_004.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_005.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_006.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_007.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_008.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_009.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_010.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_011.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_012.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_013.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_014.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_015.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_016.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_017.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_018.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_019.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_020.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_021.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_022.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_023.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_024.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_025.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_026.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_027.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_028.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_029.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_030.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_031.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_032.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_033.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_034.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_035.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_036.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_037.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_038.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_039.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_040.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_041.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/0/lait 0_Clip_042.webp"
    pause 0.05

# Lait - 2e versement (40cl)
image anim_lait_2:
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_001.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_002.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_003.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_004.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_005.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_006.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_007.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_008.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_009.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_010.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_011.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_012.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_013.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_014.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_015.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_016.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_017.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_018.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_019.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_020.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_021.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_022.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_023.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_024.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_025.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_026.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_027.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_028.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_029.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_030.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_031.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_032.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_033.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_034.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_035.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_036.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_037.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_038.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_039.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_040.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_041.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/1/lait 1_Clip_042.webp"
    pause 0.05

# Lait - 3e versement (60cl)
image anim_lait_3:
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_001.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_002.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_003.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_004.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_005.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_006.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_007.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_008.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_009.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_010.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_011.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_012.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_013.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_014.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_015.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_016.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_017.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_018.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_019.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_020.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_021.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_022.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_023.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_024.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_025.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_026.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_027.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_028.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_029.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_030.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_031.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_032.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_033.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_034.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_035.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_036.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_037.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_038.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_039.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_040.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_041.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/2/lait 2_Clip_042.webp"
    pause 0.05

# Lait - 4e versement (80cl)
image anim_lait_4:
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_001.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_002.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_003.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_004.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_005.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_006.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_007.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_008.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_009.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_010.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_011.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_012.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_013.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_014.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_015.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_016.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_017.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_018.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_019.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_020.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_021.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_022.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_023.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_024.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_025.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_026.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_027.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_028.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_029.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_030.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_031.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_032.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_033.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_034.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_035.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_036.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_037.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_038.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_039.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_040.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_041.webp"
    pause 0.05
    "assets/Chapitre 02/kitchen/recette_scene/animations/Lait/3/lait 3_Clip_042.webp"
    pause 0.05


# Oeuf : animation cassage œuf (chaque 2e frame)
image anim_oeuf:
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_001.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_003.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_005.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_007.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_009.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_011.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_013.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_015.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_017.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_019.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_021.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_023.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/oeuf/oeuf_Clip_025.webp"
    pause 0.08

# Sucre : animation (chaque 2e frame)
image anim_sucre:
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_001.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_003.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_005.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_007.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_009.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_011.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_013.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_015.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_017.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_019.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_021.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_023.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_025.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Sucre/sucre_Clip_027.webp"
    pause 0.08

# Verre doseur : animation versement (fin de recette)
image anim_verre_doseur:
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_001.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_004.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_007.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_010.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_013.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_016.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_019.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_022.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_025.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_028.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_031.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_034.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_037.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/VerreDoseur/verre doseur_Clip_038.webp"
    pause 0.08

# Récipient : animation versement dans le saladier (début phase mélange)
image anim_recipient:
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_001.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_004.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_007.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_010.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_013.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_016.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_019.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_022.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_025.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_028.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_031.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_034.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_037.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/Récipient/récipient_Clip_040.webp"
    pause 0.08

# Batteur Mix : animation fouet mélange (4 clics)
image anim_batteur_mix:
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_001.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_003.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_005.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_007.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_009.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_011.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_013.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_015.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_017.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_019.webp"
    pause 0.08
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_021.webp"
    pause 0.08

# ---------- CUISSON CRÊPES ----------
image bg_cuisson = "assets/Chapitre 02/kitchen/cuisson_crepe_scene/bgcuissoncrepe.webp"
image obj_poel_vide = "assets/Chapitre 02/kitchen/cuisson_crepe_scene/poelVide.webp"
image obj_pate_blanche = "assets/Chapitre 02/kitchen/cuisson_crepe_scene/pateBlanche.webp"
image obj_pate_doree = "assets/Chapitre 02/kitchen/cuisson_crepe_scene/pateDoree.webp"
image obj_pate_brulee = "assets/Chapitre 02/kitchen/cuisson_crepe_scene/pateBrule.webp"

# Louche : animation versement pâte
image anim_louche:
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_001.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_004.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_007.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_010.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_013.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_016.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_019.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_022.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_025.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_028.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_031.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_034.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_037.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_040.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_043.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_046.webp"
    pause 0.07
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_048.webp"
    pause 0.07

# Time machine
image bg_timemachine_static = "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00000.webp"

# ---------- TIME MACHINE LOOP (chaque 5e frame, ~28 frames) ----------
image timemachine_loop_anim:
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00000.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00005.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00010.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00015.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00020.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00025.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00030.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00035.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00040.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00045.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00050.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00055.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00060.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00065.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00070.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00075.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00080.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00085.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00090.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00095.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00100.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00105.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00110.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00115.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00120.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00125.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00130.webp"
    pause 0.12
    "assets/Chapitre 02/time_machine/time_machine_loop/VN_chap2_BG04_V05_00135.webp"
    pause 0.12
    repeat

# ---------- CAFÉ OVERFLOW ANIMATION (chaque 5e frame) ----------
image cafe_overflow_anim:
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_001.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_005.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_010.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_015.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_020.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_025.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_030.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_035.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_040.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_045.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_050.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_055.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_060.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_065.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_070.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_075.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_080.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_085.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_090.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_095.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_100.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_105.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_110.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_115.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_120.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_125.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_130.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/anim_cafee_qui_deborde/VN_chap2_anim-01_135.webp"
    pause 0.1

# ---------- BATTEUR MIX ANIMATION ----------
image batteur_mix_anim:
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_001.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_003.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_005.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_007.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_009.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_011.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_013.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_015.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_017.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_019.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/recette_scene/animations/BatteurMix/batteur mix_Clip_021.webp"
    pause 0.1

# ---------- LOUCHE ANIMATION ----------
image louche_verse_anim:
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_001.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_003.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_005.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_007.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_009.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_011.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_013.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_015.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_017.webp"
    pause 0.1
    "assets/Chapitre 02/kitchen/cuisson_crepe_scene/anim louche_export_v2/louche_Clip_019.webp"
    pause 0.1
