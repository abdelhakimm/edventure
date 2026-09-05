# ---------- VARIABLES D'ÉTAT CHAPITRE 3 ----------
init -5 python:
    def is_in_exercise_or_activity():
        exercise_activity_screens = [
            # Mini-jeu crêpes / cuisine Ch1 & Ch2
            "ch1_crepes_screen", "ch1_crepe_game", "crepe_minigame", "crepes_screen",
            "ch2_cafe_order", "ch2_cafe_qcm", "ch2_recette", "ch2_melange", "ch2_cuisson",
            "ch2_bagdad_puzzle_screen", "ch2_qcm_implicite",
            # Exercices et activités Ch3
            "ch3_excel_quiz_1_screen", "ch3_decision_tree_screen",
            "ch3_prompt_selection_screen", "ch3_ex4_ai_analysis_screen",
            "ch3_ex5_qualitative_screen", "ch3_tree_problem_qcm_screen",
            "ch3_spreadsheet_help_modal", "ch3_excel_results_modal",
            "ch3_ex4_results_modal", "ch3_ex5_results_modal"
        ]
        for scr_name in exercise_activity_screens:
            if renpy.get_screen(scr_name):
                return True
        return False

    def is_phone_available():
        # 1. Inactif si désactivé/verrouillé explicitement
        if getattr(store, "phone_disabled", False) or getattr(store, "phone_locked", False):
            return False
            
        # 2. Inactif (GRISÉ) pendant les répliques de dialogue ("say" screen) et les choix ("choice")
        if renpy.get_screen("say") or renpy.get_screen("choice"):
            return False
            
        # 3. Inactif (GRISÉ) si le téléphone lui-même ou certaines modales exclusives sont ouvertes
        modal_blocks = [
            "ch3_superphone_screen", "ch3_pc_password_screen",
            "ch3_newspaper_modal", "ch3_inventory_modal", "ch3_codex_modal",
            "ch3_demo_end_screen"
        ]
        for scr_name in modal_blocks:
            if renpy.get_screen(scr_name):
                return False
                
        # Remarque : Pendant les exercices et activités, le téléphone reste vert et accessible.
        return True

default ch3_phone_called = True
default ch3_radio_played = False
default ch3_in_kitchen = False
default ch3_pc_attempted = False
default ch3_journal_read = False
default ch3_journal_in_inventory = False
default ch3_superette_q1 = False
default ch3_superette_q2 = False
default ch3_visited_superette = False
default ch3_training_completed = False
default ch3_codex_unlocked = False


# Variables de score et exercices
default ch3_score = 0
default ch3_excel_tries = 0
default ch3_occurrences_tries = 0
default ch3_excel_q1_ans = ""
default ch3_excel_q2_ans = ""
default ch3_excel_q3_ans = ""
default ch3_excel_q4_ans = ""
default ch3_excel_q5_ans = ""
default ch3_excel_q6_ans = ""

default ch3_ex4_q1_ans = ""
default ch3_ex4_q2_ans = ""
default ch3_ex4_q2a_ans = ""
default ch3_ex4_q2b_ans = ""
default ch3_ex4_q2c_ans = ""
default ch3_ex4_q3_ans = ""


default ch3_ex5_q1_ans = ""
default ch3_ex5_q2_ans = ""
default ch3_ex5_q3_ans = ""
default ch3_ex5_q4_ans = ""
default ch3_ex5_q5_ans = ""
default ch3_ex5_q6_ans = ""
default ch3_ex5_q7_ans = ""
default ch3_ex5_q8_ans = ""
default ch3_ex5_q9_ans = ""



# ---------- FONCTION TÉLÉCHARGEMENT COMPATIBLE WEB (HTML5) ET BUREAU ----------
init python:
    import base64
    import os
    import subprocess

    def download_file_web(file_path, filename):
        """Téléchargement réel sur Web (HTML5) et ouverture automatique sur Bureau."""
        try:
            with renpy.file(file_path) as f:
                content = f.read()
            b64_content = base64.b64encode(content).decode('ascii')
            
            # Script JavaScript (Blob URL) pour déclencher le VRAI téléchargement navigateur en version Web
            js_code = f"""
            (function() {{
                var byteCharacters = atob('{b64_content}');
                var byteNumbers = new Array(byteCharacters.length);
                for (var i = 0; i < byteCharacters.length; i++) {{
                    byteNumbers[i] = byteCharacters.charCodeAt(i);
                }}
                var byteArray = new Uint8Array(byteNumbers);
                var blob = new Blob([byteArray], {{type: 'application/octet-stream'}});
                var link = document.createElement('a');
                link.href = window.URL.createObjectURL(blob);
                link.download = '{filename}';
                document.body.appendChild(link);
                link.click();
                document.body.removeChild(link);
            }})();
            """
            
            # 1. Tentative sur le Build Web (Emscripten / HTML5)
            try:
                import emscripten
                emscripten.run_script(js_code)
                renpy.notify(f"📥 Téléchargement Web de {filename} lancé !")
                return
            except Exception:
                pass

            # 2. Fallback pour le test Bureau (Desktop local)
            downloads_dir = os.path.join(os.path.expanduser('~'), 'Downloads')
            if not os.path.exists(downloads_dir):
                downloads_dir = os.path.expanduser('~')
            
            target_path = os.path.join(downloads_dir, filename)
            with open(target_path, 'wb') as out_f:
                out_f.write(content)
            
            # Ouvrir le fichier immédiatement sur l'ordinateur de l’utilisateur
            try:
                if os.name == 'posix':
                    subprocess.Popen(['xdg-open', target_path])
                elif os.name == 'nt':
                    os.startfile(target_path)
            except Exception:
                pass
                
            renpy.notify(f"📂 Fichier enregistré et ouvert : {filename}")
            
        except Exception as e:
            renpy.notify(f"Erreur : {str(e)}")

    def speaker_callback(event, interact=True, name=None, **kwargs):
        if event == "begin":
            store.speaking_character = name
        elif event == "end":
            if getattr(store, "speaking_character", None) == name:
                store.speaking_character = None

# ---------- PERSONNAGES CHAPITRE 3 ----------
define father = Character("Père", color="#4b8bbe", callback=lambda event, **kw: speaker_callback(event, name="father", **kw))
define trainer = Character("Samir", color="#2b9348", callback=lambda event, **kw: speaker_callback(event, name="trainer", **kw))
define v = Character("Voix", color="#9c27b0", callback=lambda event, **kw: speaker_callback(event, name="v", **kw))

# Sprites Père
image father idle = "assets/characters/father/pere_inquiet_1.webp"
image father talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/father/pere_inquiet_1.webp",
         "assets/characters/father/pere_inquiet_2.webp",
         "assets/characters/father/pere_inquiet_3.webp",
         "assets/characters/father/pere_inquiet_2.webp"][int(st / 0.12) % 4],
        0.12
    ) if getattr(store, "speaking_character", None) == "father" else (
        "assets/characters/father/pere_inquiet_1.webp",
        0.1
    )
)

image father songeur idle = "assets/characters/father/pere_songeur1.webp"
image father songeur talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/father/pere_songeur1.webp",
         "assets/characters/father/pere_songeur2.webp",
         "assets/characters/father/pere_songeur3.webp",
         "assets/characters/father/pere_songeur2.webp"][int(st / 0.12) % 4],
        0.12
    ) if getattr(store, "speaking_character", None) == "father" else (
        "assets/characters/father/pere_songeur1.webp",
        0.1
    )
)


image father neutral_talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/father/pere_neutre1.webp",
         "assets/characters/father/pere_neutre2.webp",
         "assets/characters/father/pere_neutre3.webp",
         "assets/characters/father/pere_neutre2.webp"][int(st / 0.12) % 4],
        0.12
    ) if getattr(store, "speaking_character", None) == "father" else (
        "assets/characters/father/pere_neutre1.webp",
        0.1
    )
)

# Sprites Formateur Samir
image trainer idle = "assets/characters/trainer/Pause défaut/newdoc_default1_1920x1080_cropped.webp"
image trainer talk = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/trainer/Pause défaut/newdoc_default1_1920x1080_cropped.webp",
         "assets/characters/trainer/Pause défaut/newdoc_default2_1920x1080_cropped.webp",
         "assets/characters/trainer/Pause défaut/newdoc_default3_1920x1080_cropped.webp",
         "assets/characters/trainer/Pause défaut/newdoc_default2_1920x1080_cropped.webp"][int(st / 0.12) % 4],
        0.12
    ) if getattr(store, "speaking_character", None) == "trainer" else (
        "assets/characters/trainer/Pause défaut/newdoc_default1_1920x1080_cropped.webp",
        0.1
    )
)

image trainer cool = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/trainer/Pose cool/newdoc_cool1_1920x1080_cropped.webp",
         "assets/characters/trainer/Pose cool/newdoc_cool2_1920x1080_cropped.webp",
         "assets/characters/trainer/Pose cool/newdoc_cool3_1920x1080_cropped.webp",
         "assets/characters/trainer/Pose cool/newdoc_cool2_1920x1080_cropped.webp"][int(st / 0.12) % 4],
        0.12
    ) if getattr(store, "speaking_character", None) == "trainer" else (
        "assets/characters/trainer/Pose cool/newdoc_cool1_1920x1080_cropped.webp",
        0.1
    )
)

image trainer upset = DynamicDisplayable(
    lambda st, at: (
        ["assets/characters/trainer/Pose dubitatif/newdoc_upset1_1920x1080_cropped.webp",
         "assets/characters/trainer/Pose dubitatif/newdoc_upset2_1920x1080_cropped.webp",
         "assets/characters/trainer/Pose dubitatif/newdoc_upset3_1920x1080_cropped.webp",
         "assets/characters/trainer/Pose dubitatif/newdoc_upset2_1920x1080_cropped.webp"][int(st / 0.12) % 4],
        0.12
    ) if getattr(store, "speaking_character", None) == "trainer" else (
        "assets/characters/trainer/Pose dubitatif/newdoc_upset1_1920x1080_cropped.webp",
        0.1
    )
)

# ---------- TRANSFORMS & ANIMATIONS ----------
transform phone_vibrate:
    xalign 0.95
    yalign 0.05
    block:
        linear 0.05 xoffset -5 yoffset 2
        linear 0.05 xoffset 5 yoffset -2
        linear 0.05 xoffset -3 yoffset -1
        linear 0.05 xoffset 3 yoffset 1
        linear 0.05 xoffset 0 yoffset 0
        pause 0.2
        repeat

transform phone_normal:
    xalign 0.95
    yalign 0.05

transform radio_chap3_pos:
    xalign 0.20
    yalign 0.65
    zoom 1.0

transform pc_chap3_pos:
    xalign 0.50
    yalign 0.60
    zoom 1.0

transform kitchen_door_pos:
    xalign 0.05
    yalign 0.50

transform trainer_pos:
    xalign 0.50
    yalign 1.0
    zoom 0.85


transform father_in_phone:
    xalign 0.5
    yalign 0.58
    zoom 0.65
    xzoom -1.0

transform father_superette_pos:
    xalign 0.85
    yalign 1.0
    zoom 0.82
    xzoom -1.0




# ---------- IMAGES & DÉCORS ----------
image bg bedroom_daylight = Transform("assets/Chapitre 02/room_day/bg_room_day.webp", size=(1920, 1080))
image pc_chambre_day = Transform("assets/Chapitre 02/room_day/pc_room_day.webp", xalign=0.5, yalign=0.5)
image radio_day = Transform("assets/Chapitre 02/room_day/radio_room_day.webp", xalign=0.5, yalign=0.5)

image radio_allumee_day_anim = "obj_radio_room_day_anim"


image bg kitchen_empty = Transform("assets/Chapitre 03/1_Cuisine/bg_kitchen_empty.webp", size=(1920, 1080))
image object_newspaper_table = Transform("assets/Chapitre 03/1_Cuisine/object_newspaper.webp", zoom=0.75)
image object_newspaper_table_hover = Transform("assets/Chapitre 03/1_Cuisine/object_newspaper.webp", zoom=0.80, matrixcolor=BrightnessMatrix(0.25))
image journal_article = Transform("assets/Chapitre 03/1_Cuisine/article_newspaper.webp", zoom=0.92, xalign=0.5, yalign=0.5)







image bg map_mindventure = Transform("assets/Chapitre 03/2_Carte/map_mindventure.webp", size=(1920, 1080))
image bg_map_mindventure = Transform("assets/Chapitre 03/2_Carte/map_mindventure.webp", size=(1920, 1080))
image bg superette_day = Transform("assets/Chapitre 03/3_Superette/bg_superette_day.webp", size=(1920, 1080))
image bg training_center = Transform("assets/Chapitre 03/4_Formation/bg_training_center.webp", size=(1920, 1080))

image superphone_frame = Transform("assets/Chapitre 03/1_Cuisine/superphone_empty.webp", xalign=0.5, yalign=0.5)
image superphone_wallpaper = Transform("assets/Chapitre 03/1_Cuisine/superphone_shop_wallpaper.webp", xalign=0.5, yalign=0.5)
image superphone_regular_wallpaper = Transform("assets/Chapitre 02/superphone_regular-wallpaper.webp", xalign=0.5, yalign=0.5, xysize=(380, 800))
image icon_map = Text("🗺️\nCarte", size=44, color="#ffffff", text_align=0.5, outlines=[(2, "#000000", 0, 0)])

image icon_phone_call = "assets/ui/phone_icon.webp"

# ---------- AUDIO ALIASES CHAPITRE 3 ----------
define audio.sound_back_from_time_travel = "assets/Chapitre 03/1_Cuisine/sound_back_from_time_travel.ogg"
define audio.phone_ring = "assets/soundtracks/sound_effects/phone_ring.ogg"
define audio.soundtrack_radio_v2 = "assets/Chapitre 03/1_Cuisine/soundtrack_radio-2-v2.ogg"
define audio.soundtrack_empty_room = "assets/Chapitre 03/1_Cuisine/soundtrack_empty_room.ogg"
define audio.soundtrack_map = "assets/Chapitre 03/2_Carte/soundtrack_map.ogg"
define audio.soundtrack_urban_traffic = "assets/Chapitre 03/3_Superette/soundtrack_urban_traffic_ambience.ogg"
define audio.soundtrack_classroom = "assets/Chapitre 03/4_Formation/soundtrack_classroom_ambience.ogg"

define audio.a_voice_chap3_1 = "assets/voices/a_voice/a_voice_chap3_1.ogg"
define audio.a_voice_chap3_2 = "assets/voices/a_voice/a_voice_chap3_2.ogg"
define audio.a_voice_chap3_2b = "assets/voices/a_voice/a_voice_chap3_2b.ogg"

define audio.a_voice_chap3_3 = "assets/voices/a_voice/a_voice_chap3_3.ogg"
define audio.a_voice_chap3_4 = "assets/voices/a_voice/a_voice_chap3_4.ogg"
define audio.a_voice_chap3_5 = "assets/voices/a_voice/a_voice_chap3_5.ogg"
define audio.a_voice_chap3_6 = "assets/voices/a_voice/a_voice_chap3_6.ogg"
define audio.a_voice_chap3_7 = "assets/voices/a_voice/a_voice_chap3_7.ogg"
define audio.a_voice_chap3_10 = "assets/voices/a_voice_chap3_10.ogg"
define audio.a_voice_chap3_11 = "assets/voices/a_voice_chap3_11.ogg"
define audio.a_voice_chap3_12 = "assets/voices/a_voice_chap3_12.ogg"

define audio.trainer_chap3_25b = "assets/voices/trainer_chap3_25b.ogg"
define audio.trainer_chap3_25c = "assets/voices/trainer_chap3_25c.ogg"
define audio.trainer_chap3_25d = "assets/voices/trainer_chap3_35d.ogg"
define audio.trainer_chap3_25e = "assets/voices/trainer_chap3_35e.ogg"
define audio.trainer_chap3_25f = "assets/voices/trainer_chap3_35f.ogg"
define audio.a_voice_chap3_8 = "assets/voices/a_voice/a_voice_chap3_8.ogg"
define audio.a_voice_chap3_9 = "assets/voices/a_voice/a_voice_chap3_9.ogg"




