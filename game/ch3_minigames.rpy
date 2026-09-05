# ---------- MINI-JEUX & EXERCICES PÉDAGOGIQUES DU CHAPITRE 3 ----------

# ----------------------------------------------------------------------
# EXERCICE 1 : ANALYSE QUANTITATIVE EXCEL
# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# EXERCICE 1 : ANALYSE QUANTITATIVE EXCEL
# ----------------------------------------------------------------------
screen ch3_excel_quiz_1_screen():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 1020
        ysize 800
        padding (35, 20)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        vbox:
            spacing 14
            align (0.5, 0.5)
            
            text "Exercice 1 : Analyse quantitative avec un tableur" size 28 color "#F9A31A" bold True align (0.5, 0.0)
            text "Téléchargez le fichier avis_superette.xls, puis ouvrez-le dans le tableur de votre choix afin de répondre aux questions suivantes :" size 17 color "#ffffff" align (0.5, 0.0) text_align 0.5
            
            hbox:
                spacing 25
                xalign 0.5
                textbutton "📥 Télécharger avis_superette.xls":
                    text_size 18
                    text_color "#F9A31A"
                    text_hover_color "#ffffff"
                    action Function(download_file_web, "assets/avis_superette.xlsx", "avis_superette.xls")
                textbutton "📥 Télécharger avis_superette.csv":
                    text_size 18
                    text_color "#F9A31A"
                    text_hover_color "#ffffff"
                    action Function(download_file_web, "assets/avis_superette.csv", "avis_superette.csv")
            
            null height 15
            
            vbox:
                spacing 10
                xalign 0.5
                
                # Question 1
                fixed:
                    xsize 920
                    ysize 42
                    text "1. Combien d'avis contient ce fichier ?" size 17 color "#ffffff" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_excel_q1_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 670
                        yalign 0.5
                        xsize 240
                        ysize 40
                        input value VariableInputValue("ch3_excel_q1_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Question 2
                fixed:
                    xsize 920
                    ysize 42
                    text "2. Combien d'avis ont une note de 4 ou 5 étoiles ?" size 17 color "#ffffff" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_excel_q2_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 670
                        yalign 0.5
                        xsize 240
                        ysize 40
                        input value VariableInputValue("ch3_excel_q2_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Question 3
                fixed:
                    xsize 920
                    ysize 42
                    text "3. Combien d'avis ont une note de 1 ou 2 étoiles ?" size 17 color "#ffffff" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_excel_q3_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 670
                        yalign 0.5
                        xsize 240
                        ysize 40
                        input value VariableInputValue("ch3_excel_q3_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Question 4
                fixed:
                    xsize 920
                    ysize 42
                    text "4. Quel est l'avis le plus récent (JJ/MM/AAAA) ?" size 17 color "#ffffff" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_excel_q4_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 670
                        yalign 0.5
                        xsize 240
                        ysize 40
                        input value VariableInputValue("ch3_excel_q4_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Question 5
                fixed:
                    xsize 920
                    ysize 42
                    text "5. Quel est l'avis le plus ancien (JJ/MM/AAAA) ?" size 17 color "#ffffff" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_excel_q5_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 670
                        yalign 0.5
                        xsize 240
                        ysize 40
                        input value VariableInputValue("ch3_excel_q5_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Question 6
                fixed:
                    xsize 920
                    ysize 42
                    text "6. Quelle est la note moyenne de la supérette ? (2 décimales)" size 17 color "#ffffff" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_excel_q6_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 670
                        yalign 0.5
                        xsize 240
                        ysize 40
                        input value VariableInputValue("ch3_excel_q6_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)


            null height 6
            
            vbox:
                spacing 10
                xalign 0.5
                hbox:
                    spacing 30
                    xalign 0.5
                    
                    textbutton "Recommencer":
                        text_size 22
                        text_color "#ffffff"
                        padding (22, 8)
                        background Frame("#F15A22", 8, 8)
                        hover_background Frame("#f47b4e", 8, 8)
                        action [SetVariable("ch3_excel_q1_ans", ""), SetVariable("ch3_excel_q2_ans", ""), SetVariable("ch3_excel_q3_ans", ""), SetVariable("ch3_excel_q4_ans", ""), SetVariable("ch3_excel_q5_ans", ""), SetVariable("ch3_excel_q6_ans", "")]

                    textbutton "Valider":
                        text_size 22
                        text_color "#ffffff"
                        padding (22, 8)
                        background Frame("#50B748", 8, 8)
                        hover_background Frame("#64c45c", 8, 8)
                        action Return("submit_excel_quiz")

                textbutton "Besoin d'aide pour utiliser un tableur ?":
                    xalign 0.5
                    text_size 16
                    text_color "#F9A31A"
                    text_hover_color "#ffffff"
                    action Show("ch3_spreadsheet_help_modal")



# Modal d'affichage des bons résultats d'Excel
screen ch3_excel_results_modal():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 760
        ysize 520
        padding (40, 30)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        # 1. Titre en haut avec marge
        text "Voici les bonnes réponses :" size 30 color "#F9A31A" bold True xalign 0.5 ypos 10
        
        # 2. Réponses au centre avec texte blanc agrandi
        grid 2 6:
            align (0.5, 0.48)
            spacing 14
            
            text "1. Nombre total d'avis :" size 20 color "#ffffff" bold True
            text "102" size 20 color "#F9A31A" bold True
            
            text "2. Avis positifs (4 ou 5 étoiles) :" size 20 color "#ffffff" bold True
            text "57" size 20 color "#F9A31A" bold True
            
            text "3. Avis négatifs (1 ou 2 étoiles) :" size 20 color "#ffffff" bold True
            text "27" size 20 color "#F9A31A" bold True
            
            text "4. Avis le plus récent :" size 20 color "#ffffff" bold True
            text "05/07/2026" size 20 color "#F9A31A" bold True
            
            text "5. Avis le plus ancien :" size 20 color "#ffffff" bold True
            text "12/04/2016" size 20 color "#F9A31A" bold True
            
            text "6. Note moyenne :" size 20 color "#ffffff" bold True
            text "3,45" size 20 color "#F9A31A" bold True
        
        # 3. Bouton en bas avec marge
        textbutton "Fermer":
            xalign 0.5
            yalign 0.92
            text_size 22
            text_color "#ffffff"
            text_bold True
            padding (30, 10)
            background Frame("#F15A22", 8, 8)
            hover_background Frame("#f47b4e", 8, 8)
            action Return("close_results")


# Modal Tutoriels vidéo pour Tableur
screen ch3_spreadsheet_help_modal():
    modal True
    zorder 200
    default help_tab = "filters"
    
    frame:
        background Frame("assets/ui/popup_bg_help_video.png", 25, 25)
        xalign 0.5
        yalign 0.5
        xsize 1020
        ysize 800
        padding (35, 25)
        
        vbox:
            spacing 18
            hbox:
                xfill True
                text "Tutoriels vidéo" size 28 color "#F9A31A" bold True xalign 0.0
                textbutton "✕":
                    xalign 1.0
                    action Hide("ch3_spreadsheet_help_modal")
                    text_size 24
                    text_color "#ffffff"
                    text_hover_color "#F9A31A"
            
            hbox:
                spacing 20
                xalign 0.5
                textbutton "Connaître le nombre de cellules sélectionnées":
                    action SetScreenVariable("help_tab", "numbers")
                    text_size 16
                    text_bold True
                    text_color ("#F9A31A" if help_tab == "numbers" else "#ffffff")
                textbutton "Utiliser les filtres":
                    action SetScreenVariable("help_tab", "filters")
                    text_size 16
                    text_bold True
                    text_color ("#F9A31A" if help_tab == "filters" else "#ffffff")
                textbutton "Calculer une moyenne":
                    action SetScreenVariable("help_tab", "average")
                    text_size 16
                    text_bold True
                    text_color ("#F9A31A" if help_tab == "average" else "#ffffff")
            
            if help_tab == "numbers":
                add Movie(channel="movie_help", play="assets/videos/video_spreadsheet_numbers_fr.webm", side_mask=False) xalign 0.5 yalign 0.5 xsize 900 ysize 580
            elif help_tab == "filters":
                add Movie(channel="movie_help", play="assets/videos/video_spreadsheet_filters_fr.webm", side_mask=False) xalign 0.5 yalign 0.5 xsize 900 ysize 580
            elif help_tab == "average":
                add Movie(channel="movie_help", play="assets/videos/video_spreadsheet_average_fr.webm", side_mask=False) xalign 0.5 yalign 0.5 xsize 900 ysize 580



# ----------------------------------------------------------------------
# EXERCICE 2 : ARBRE DE DÉCISION (INTERACTIF DRAG & DROP)
# ----------------------------------------------------------------------
default tree_slot_1 = None
default tree_slot_2 = None
default tree_slot_3 = None
default tree_reset_count = 0

init python:
    def reset_tree_slots():
        store.tree_slot_1 = None
        store.tree_slot_2 = None
        store.tree_slot_3 = None
        store.tree_reset_count += 1
        renpy.restart_interaction()

    def select_tree_rule(rule_id):
        if store.tree_slot_1 is None:
            store.tree_slot_1 = rule_id
        elif store.tree_slot_2 is None and store.tree_slot_1 != rule_id:
            store.tree_slot_2 = rule_id
        elif store.tree_slot_3 is None and store.tree_slot_1 != rule_id and store.tree_slot_2 != rule_id:
            store.tree_slot_3 = rule_id

    def drop_rule_on_slot(drags, drop):
        if not drop:
            return
        drag_name = drags[0].drag_name
        drop_name = drop.drag_name
        
        if drag_name.startswith("rule_") and drop_name.startswith("slot_"):
            slot_num = int(drop_name.split("_")[1])
            if slot_num == 1:
                store.tree_slot_1 = drag_name
            elif slot_num == 2:
                store.tree_slot_2 = drag_name
            elif slot_num == 3:
                store.tree_slot_3 = drag_name
            renpy.restart_interaction()

screen ch3_decision_tree_screen(show_solution=False):
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 1240
        ysize 840
        padding (25, 20)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        
        vbox:
            spacing 10
            align (0.5, 0.0)
            
            text "Exercice 2 : Construction de l'arbre de décision binaire" size 28 color "#F9A31A" bold True align (0.5, 0.0)
            if show_solution:
                null height 10
                text "Voici la solution de l'arbre de décision :" size 25 color "#50B748" bold True align (0.5, 0.0)
                null height 10
            
            null height 15
            
            # --- CANVAS ARBRE BINAIRE (AVEC DRAG & DROP UNIFIÉ) ---
            fixed:
                xsize 1180
                ysize 470
                xalign 0.5

                # Racine Entrée
                frame:
                    xpos 250 ypos 0 xsize 220 ysize 34 padding (4, 4) background Frame("#2F4560", 6, 6)
                    text "Avis clients" size 16 color "#ffffff" align (0.5, 0.5) bold True
                
                text "↓" size 18 color "#ffffff" xpos 350 ypos 34
                
                # Flèches Branche 1
                text "Non ↙" size 14 color "#d32f2f" bold True xpos 70 ypos 110
                text "↘ Oui" size 14 color "#50B748" bold True xpos 460 ypos 110
                
                # Feuille Non 1
                frame:
                    xpos 10 ypos 132 xsize 160 ysize 46 padding (4, 4) background Frame("#d32f2f", 6, 6)
                    text "Ignorer" size 15 color "#ffffff" align (0.5, 0.5) bold True

                # Flèches Branche 2
                text "Non ↙" size 14 color "#d32f2f" bold True xpos 290 ypos 190
                text "↘ Oui" size 14 color "#50B748" bold True xpos 680 ypos 190
                
                # Feuille Non 2
                frame:
                    xpos 220 ypos 212 xsize 175 ysize 46 padding (4, 4) background Frame("#d32f2f", 6, 6)
                    text "Faible priorité" size 15 color "#ffffff" align (0.5, 0.5) bold True

                # Flèches Branche 3
                text "Non ↙" size 14 color "#d32f2f" bold True xpos 510 ypos 270
                text "↘ Oui" size 14 color "#50B748" bold True xpos 900 ypos 270
                
                # Feuille Non 3
                frame:
                    xpos 440 ypos 292 xsize 175 ysize 52 padding (4, 4) background Frame("#d32f2f", 6, 6)
                    text "Pas exploitable" size 15 color "#ffffff" align (0.5, 0.5) bold True

                # Feuille Finale (Oui 3)
                frame:
                    xpos 660 ypos 292 xsize 480 ysize 52 padding (4, 4) background Frame("#50B748", 6, 6)
                    text "Conservé" size 16 color "#ffffff" align (0.5, 0.5) bold True

                if not show_solution:
                    text "Complète l'arbre de décision en faisant glisser chaque règle ci-dessous au bon endroit." size 16 color "#ffffff" xpos 70 ypos 362 bold True

                # --- UN UNIQUE DRAGGROUP POUR SLOTS ET CARTES ---
                draggroup id ("tree_draggroup_" + str(tree_reset_count)):
                    # SLOT 1
                    drag:
                        drag_name "slot_1"
                        draggable False
                        droppable True
                        dragged drop_rule_on_slot
                        xpos 120 ypos 52
                        button:
                            xsize 480 ysize 55 padding (6, 6)
                            action SetVariable("tree_slot_1", None)
                            if tree_slot_1 is None:
                                background Frame("#2F456088", 6, 6)
                                hover_background Frame("#2F4560aa", 6, 6)
                                text "Déposez la 1ère règle ici" size 15 color "#94a3b8" align (0.5, 0.5)
                            else:
                                background (Frame("#50B748", 6, 6) if show_solution else Frame("#2F4560", 6, 6))
                                hover_background (Frame("#50B748", 6, 6) if show_solution else Frame("#2F4560", 6, 6))
                                if tree_slot_1 == "rule_1":
                                    text "Présence d'un commentaire" size 16 color "#ffffff" align (0.5, 0.5) bold True
                                elif tree_slot_1 == "rule_2":
                                    text "Commentaire < 5 ans" size 16 color "#ffffff" align (0.5, 0.5) bold True
                                elif tree_slot_1 == "rule_3":
                                    text "Commentaire détaillé" size 16 color "#ffffff" align (0.5, 0.5) bold True

                    # SLOT 2
                    drag:
                        drag_name "slot_2"
                        draggable False
                        droppable True
                        dragged drop_rule_on_slot
                        xpos 340 ypos 132
                        button:
                            xsize 480 ysize 55 padding (6, 6)
                            action SetVariable("tree_slot_2", None)
                            if tree_slot_2 is None:
                                background Frame("#2F456088", 6, 6)
                                hover_background Frame("#2F4560aa", 6, 6)
                                text "Déposez la 2ème règle ici" size 15 color "#94a3b8" align (0.5, 0.5)
                            else:
                                background (Frame("#50B748", 6, 6) if show_solution else Frame("#2F4560", 6, 6))
                                hover_background (Frame("#50B748", 6, 6) if show_solution else Frame("#2F4560", 6, 6))
                                if tree_slot_2 == "rule_1":
                                    text "Présence d'un commentaire" size 16 color "#ffffff" align (0.5, 0.5) bold True
                                elif tree_slot_2 == "rule_2":
                                    text "Commentaire < 5 ans" size 16 color "#ffffff" align (0.5, 0.5) bold True
                                elif tree_slot_2 == "rule_3":
                                    text "Commentaire détaillé" size 16 color "#ffffff" align (0.5, 0.5) bold True

                    # SLOT 3
                    drag:
                        drag_name "slot_3"
                        draggable False
                        droppable True
                        dragged drop_rule_on_slot
                        xpos 560 ypos 212
                        button:
                            xsize 480 ysize 55 padding (6, 6)
                            action SetVariable("tree_slot_3", None)
                            if tree_slot_3 is None:
                                background Frame("#2F456088", 6, 6)
                                hover_background Frame("#2F4560aa", 6, 6)
                                text "Déposez la 3ème règle ici" size 15 color "#94a3b8" align (0.5, 0.5)
                            else:
                                background (Frame("#50B748", 6, 6) if show_solution else Frame("#2F4560", 6, 6))
                                hover_background (Frame("#50B748", 6, 6) if show_solution else Frame("#2F4560", 6, 6))
                                if tree_slot_3 == "rule_1":
                                    text "Présence d'un commentaire" size 16 color "#ffffff" align (0.5, 0.5) bold True
                                elif tree_slot_3 == "rule_2":
                                    text "Commentaire < 5 ans" size 16 color "#ffffff" align (0.5, 0.5) bold True
                                elif tree_slot_3 == "rule_3":
                                    text "Commentaire détaillé" size 16 color "#ffffff" align (0.5, 0.5) bold True

                    # CARTES À GLISSER POSITIONNÉES EN DESSOUS
                    if not show_solution:
                        if tree_slot_1 != "rule_1" and tree_slot_2 != "rule_1" and tree_slot_3 != "rule_1":
                            drag:
                                drag_name "rule_1"
                                droppable False
                                dragged drop_rule_on_slot
                                xpos 70 ypos 412
                                frame:
                                    background Frame("#2F4560", 6, 6)
                                    padding (14, 8)
                                    text "Présence d'un commentaire" size 16 color "#ffffff" bold True

                        if tree_slot_1 != "rule_2" and tree_slot_2 != "rule_2" and tree_slot_3 != "rule_2":
                            drag:
                                drag_name "rule_2"
                                droppable False
                                dragged drop_rule_on_slot
                                xpos 440 ypos 412
                                frame:
                                    background Frame("#2F4560", 6, 6)
                                    padding (14, 8)
                                    text "Commentaire < 5 ans" size 16 color "#ffffff" bold True

                        if tree_slot_1 != "rule_3" and tree_slot_2 != "rule_3" and tree_slot_3 != "rule_3":
                            drag:
                                drag_name "rule_3"
                                droppable False
                                dragged drop_rule_on_slot
                                xpos 780 ypos 412
                                frame:
                                    background Frame("#2F4560", 6, 6)
                                    padding (14, 8)
                                    text "Commentaire détaillé" size 16 color "#ffffff" bold True
            
            null height 15
            
            # Actions en bas
            hbox:
                spacing 30
                xalign 0.5
                
                if show_solution:
                    textbutton "Fermer":
                        action Return("submit_tree")
                        text_size 22
                        text_color "#ffffff"
                        padding (20, 10)
                        background Frame("#F15A22", 8, 8)
                        hover_background Frame("#f47b4e", 8, 8)
                else:
                    textbutton "Recommencer":
                        action [Function(reset_tree_slots), Return("reset")]
                        text_size 22
                        text_color "#ffffff"
                        padding (20, 10)
                        background Frame("#F15A22", 8, 8)
                        hover_background Frame("#f47b4e", 8, 8)
                        
                    textbutton "Valider":
                        action Return("submit_tree")
                        text_size 22
                        text_color "#ffffff"
                        padding (20, 10)
                        background Frame("#50B748", 8, 8)
                        hover_background Frame("#64c45c", 8, 8)





default ch3_selected_prompt = None

screen ch3_prompt_selection_screen():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 1150
        ysize 840
        padding (30, 20)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        
        vbox:
            spacing 14
            align (0.5, 0.5)
            
            text "Exercice 3 : Sélection du prompt optimal pour l’IA" size 26 color "#F9A31A" bold True align (0.5, 0.0)
            text "Parmi les propositions suivantes, quel prompt appliquera correctement l’arbre de décision ?" size 18 color "#ffffff" align (0.5, 0.0)
            
            null height 6
            
            vbox:
                spacing 12
                xalign 0.5
                
                # Option 1 (Prompt A)
                button:
                    xsize 1050 ysize 90 padding (20, 10)
                    action SetVariable("ch3_selected_prompt", "prompt_A")
                    if ch3_selected_prompt == "prompt_A":
                        background Frame(Solid("#50B748"), 6, 6)
                        hover_background Frame(Solid("#50B748"), 6, 6)
                    else:
                        background Frame(Solid("#2F4560"), 6, 6)
                        hover_background Frame(Solid("#354e6c"), 6, 6)
                    
                    text "Analyse ce fichier Excel et dis-moi ce que pensent les clients." size 18 color "#ffffff" align (0.5, 0.5) text_align 0.5
                
                # Option 2 (Prompt B)
                button:
                    xsize 1050 ysize 90 padding (20, 10)
                    action SetVariable("ch3_selected_prompt", "prompt_B")
                    if ch3_selected_prompt == "prompt_B":
                        background Frame(Solid("#50B748"), 6, 6)
                        hover_background Frame(Solid("#50B748"), 6, 6)
                    else:
                        background Frame(Solid("#2F4560"), 6, 6)
                        hover_background Frame(Solid("#354e6c"), 6, 6)
                    
                    text "Analyse tous les commentaires du fichier Excel et indique les principaux points forts et les principaux points faibles." size 17 color "#ffffff" align (0.5, 0.5) text_align 0.5
                
                # Option 3 (Prompt C - Bonne réponse)
                button:
                    xsize 1050 ysize 180 padding (18, 10)
                    action SetVariable("ch3_selected_prompt", "prompt_C")
                    if ch3_selected_prompt == "prompt_C":
                        background Frame(Solid("#50B748"), 6, 6)
                        hover_background Frame(Solid("#50B748"), 6, 6)
                    else:
                        background Frame(Solid("#2F4560"), 6, 6)
                        hover_background Frame(Solid("#354e6c"), 6, 6)
                    
                    text "Analyse le fichier Excel contenant les avis clients en appliquant les règles suivantes :\nConserve uniquement les avis contenant un commentaire d'au moins trois mots. Indique le nombre total d'avis retenus pour l'analyse ainsi que leur répartition entre avis positifs (notes 4-5), mitigés (note 3) et négatifs (notes 1-2). Calcule la note moyenne des avis retenus pour l'analyse, arrondie à deux décimales. Considère les avis datant de plus de cinq ans comme moins prioritaires dans ton analyse, sans les exclure. Identifie les principales attentes exprimées par les clients dans leurs commentaires." size 14 color "#ffffff" align (0.5, 0.5) text_align 0.5
                
                # Option 4 (Prompt D)
                button:
                    xsize 1050 ysize 90 padding (20, 10)
                    action SetVariable("ch3_selected_prompt", "prompt_D")
                    if ch3_selected_prompt == "prompt_D":
                        background Frame(Solid("#50B748"), 6, 6)
                        hover_background Frame(Solid("#50B748"), 6, 6)
                    else:
                        background Frame(Solid("#2F4560"), 6, 6)
                        hover_background Frame(Solid("#354e6c"), 6, 6)
                    
                    text "Analyse le fichier Excel et démontre que les clients trouvent les prix trop élevés." size 18 color "#ffffff" align (0.5, 0.5) text_align 0.5

            null height 15
            
            # Actions en bas
            hbox:
                spacing 30
                xalign 0.5
                
                textbutton "Recommencer":
                    action SetVariable("ch3_selected_prompt", None)
                    text_size 22
                    text_color "#ffffff"
                    padding (20, 10)
                    background Frame("#F15A22", 8, 8)
                    hover_background Frame("#f47b4e", 8, 8)
                
                textbutton "Valider":
                    text_size 22
                    text_color "#ffffff"
                    padding (20, 10)
                    background Frame("#50B748", 8, 8)
                    hover_background Frame("#64c45c", 8, 8)
                    if ch3_selected_prompt is not None:
                        action Return(ch3_selected_prompt)
                    else:
                        action NullAction()





# Modal de téléchargement du prompt.txt
screen ch3_download_prompt_modal():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 800
        ysize 400
        padding (30, 30)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        
        vbox:
            spacing 20
            align (0.5, 0.5)
            
            text "📄 Document Prompt pour l'IA (prompt.txt)" size 26 color "#F9A31A" bold True align (0.5, 0.0)
            text "Téléchargez le fichier texte contenant le prompt à copier-coller dans votre IA :" size 18 color "#ffffff" align (0.5, 0.0) text_align 0.5
            
            null height 10
            
            textbutton "📥 Télécharger prompt.txt":
                align (0.5, 0.5)
                text_size 22
                text_color "#F9A31A"
                action Function(download_file_web, "assets/Chapitre 03/4_Formation/prompt.txt", "prompt.txt")
            
            null height 15
            
            textbutton "Continuer après téléchargement":
                align (0.5, 1.0)
                text_size 22
                text_color "#ffffff"
                padding (18, 8)
                background Frame("#50B748", 8, 8)
                hover_background Frame("#64c45c", 8, 8)
                action Return("prompt_downloaded")


# ----------------------------------------------------------------------
# EXERCICE 4 : ANALYSE QUANTITATIVE AVEC L'IA
# ----------------------------------------------------------------------
screen ch3_ex4_ai_analysis_screen():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 1100
        ysize 840
        padding (30, 15)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        vbox:
            spacing 12
            align (0.5, 0.5)
            
            text "Exercice 4 : Analyse quantitative avec l'IA" size 28 color "#F9A31A" bold True align (0.5, 0.0)
            text "Télécharge le document texte contenant le prompt. Copie-colle son contenu dans une intelligence artificielle,\njoins le fichier Excel avis_superette.xls, puis lance l'analyse des avis clients." size 17 color "#ffffff" align (0.5, 0.0) text_align 0.5
            
            null height 4
            
            hbox:
                spacing 25
                xalign 0.5
                textbutton "📥 Télécharger prompt.txt":
                    text_size 18
                    text_color "#F9A31A"
                    text_hover_color "#ffffff"
                    action Function(download_file_web, "assets/Chapitre 03/4_Formation/prompt.txt", "prompt.txt")
            
            null height 8
            
            vbox:
                spacing 10
                xalign 0.5
                
                # Question 1
                fixed:
                    xsize 960
                    ysize 40
                    text "1. Combien d'avis ont été jugés exploitables ?" size 17 color "#ffffff" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_ex4_q1_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 700
                        yalign 0.5
                        xsize 220
                        ysize 38
                        input value VariableInputValue("ch3_ex4_q1_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Question 2 (Titre)
                fixed:
                    xsize 960
                    ysize 40
                    text "2. Comment se répartissent les avis exploitables ?" size 17 color "#ffffff" bold True yalign 0.5 xpos 0

                # Q2a
                fixed:
                    xsize 960
                    ysize 40
                    text "   - Avis positifs (4 ou 5 étoiles) ?" size 16 color "#e2e8f0" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_ex4_q2a_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 700
                        yalign 0.5
                        xsize 220
                        ysize 38
                        input value VariableInputValue("ch3_ex4_q2a_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Q2b
                fixed:
                    xsize 960
                    ysize 40
                    text "   - Avis mitigés (3 étoiles) ?" size 16 color "#e2e8f0" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_ex4_q2b_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 700
                        yalign 0.5
                        xsize 220
                        ysize 38
                        input value VariableInputValue("ch3_ex4_q2b_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Q2c
                fixed:
                    xsize 960
                    ysize 40
                    text "   - Avis négatifs (1 ou 2 étoiles) ?" size 16 color "#e2e8f0" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_ex4_q2c_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 700
                        yalign 0.5
                        xsize 220
                        ysize 38
                        input value VariableInputValue("ch3_ex4_q2c_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)
                
                # Question 3
                fixed:
                    xsize 960
                    ysize 48
                    text "3. Quelle est la note moyenne des avis exploitables,\narrondie à deux décimales ?" size 16 color "#ffffff" yalign 0.5 xpos 0
                    button:
                        action VariableInputValue("ch3_ex4_q3_ans").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (8, 4)
                        xpos 700
                        yalign 0.5
                        xsize 220
                        ysize 38
                        input value VariableInputValue("ch3_ex4_q3_ans") length 15 color "#ffffff" size 20 align (0.5, 0.5)

            null height 20
            
            # Actions en bas
            hbox:
                spacing 30
                xalign 0.5
                
                textbutton "Recommencer":
                    action [SetVariable("ch3_ex4_q1_ans", ""), SetVariable("ch3_ex4_q2_ans", ""), SetVariable("ch3_ex4_q2a_ans", ""), SetVariable("ch3_ex4_q2b_ans", ""), SetVariable("ch3_ex4_q2c_ans", ""), SetVariable("ch3_ex4_q3_ans", "")]
                    text_size 22
                    text_color "#ffffff"
                    padding (20, 10)
                    background Frame("#F15A22", 8, 8)
                    hover_background Frame("#f47b4e", 8, 8)
                
                textbutton "Valider":
                    action Return("submit_ex4")
                    text_size 22
                    text_color "#ffffff"
                    padding (20, 10)
                    background Frame("#50B748", 8, 8)
                    hover_background Frame("#64c45c", 8, 8)


# Modal des bonnes réponses pour Exercice 4
screen ch3_ex4_results_modal():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 800
        ysize 520
        padding (40, 30)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        # 1. Titre en haut avec marge
        text "Voici les bonnes réponses :" size 30 color "#F9A31A" bold True xalign 0.5 ypos 10
        
        # 2. Réponses au centre avec texte blanc agrandi
        vbox:
            align (0.5, 0.48)
            spacing 12
            
            text "• {b}71{/b} avis ont été jugés exploitables." size 21 color "#ffffff"
            null height 4
            text "Répartition des avis exploitables :" size 21 color "#F9A31A" bold True
            text "   - {b}38{/b} avis positifs (4 ou 5 étoiles)" size 20 color "#ffffff"
            text "   - {b}14{/b} avis mitigés (3 étoiles)" size 20 color "#ffffff"
            text "   - {b}19{/b} avis négatifs (1 ou 2 étoiles)" size 20 color "#ffffff"
            null height 4
            text "• {b}3,39 / 5{/b} est la nouvelle note moyenne (arrondie à deux décimales) calculée à partir des seuls avis exploitables." size 20 color "#ffffff"
        
        # 3. Bouton en bas avec marge
        textbutton "Fermer":
            xalign 0.5
            yalign 0.92
            text_size 22
            text_color "#ffffff"
            text_bold True
            padding (30, 10)
            background Frame("#F15A22", 8, 8)
            hover_background Frame("#f47b4e", 8, 8)
            action Return("close_ex4_results")




# ----------------------------------------------------------------------
# EXERCICE 5 : MESURER LA RÉCURRENCE DES ATTENTES
# ----------------------------------------------------------------------
default ch3_ex5_q1_ia1 = ""
default ch3_ex5_q1_ia2 = ""
default ch3_ex5_q2_ia1 = ""
default ch3_ex5_q2_ia2 = ""
default ch3_ex5_q3_ia1 = ""
default ch3_ex5_q3_ia2 = ""
default ch3_ex5_q4_ia1 = ""
default ch3_ex5_q4_ia2 = ""
default ch3_ex5_q5_ia1 = ""
default ch3_ex5_q5_ia2 = ""
default ch3_ex5_q6_ia1 = ""
default ch3_ex5_q6_ia2 = ""
default ch3_ex5_q7_ia1 = ""
default ch3_ex5_q7_ia2 = ""
default ch3_ex5_q8_ia1 = ""
default ch3_ex5_q8_ia2 = ""
default ch3_ex5_q9_ia1 = ""
default ch3_ex5_q9_ia2 = ""

screen ch3_ex5_qualitative_screen():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 1180
        ysize 860
        padding (30, 15)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        vbox:
            spacing 8
            align (0.5, 0.5)
            
            text "Exercice 5 : Mesurer la récurrence des attentes" size 28 color "#F9A31A" bold True align (0.5, 0.0)
            text "Télécharge le nouveau prompt prompt2.txt, puis utilise-le avec deux IA différentes (par exemple, ChatGPT et Claude). N'oublie pas de joindre le fichier avis_superette.xls." size 15 color "#ffffff" align (0.5, 0.0) text_align 0.5
            text "Combien de fois chacune de ces attentes est-elle mentionnée selon les deux IA que tu as utilisées ?" size 15 color "#F9A31A" bold True align (0.5, 0.0) text_align 0.5
            
            null height 2
            
            hbox:
                spacing 25
                xalign 0.5
                textbutton "📥 Télécharger prompt2.txt":
                    text_size 17
                    text_color "#F9A31A"
                    text_hover_color "#ffffff"
                    action Function(download_file_web, "assets/prompt2.txt", "prompt2.txt")
            
            null height 2
            
            vbox:
                spacing 6
                xalign 0.5
                
                # Entêtes des colonnes IA 1 et IA 2
                fixed:
                    xsize 1050
                    ysize 25
                    text "IA 1" size 16 color "#F9A31A" bold True xpos 25 yalign 0.5
                    text "IA 2" size 16 color "#F9A31A" bold True xpos 125 yalign 0.5

                # 1. Rénover le magasin
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q1_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q1_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q1_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q1_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "1. Rénover le magasin" size 15 color "#ffffff" yalign 0.5 xpos 210

                # 2. Proposer des prix plus compétitifs
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q2_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q2_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q2_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q2_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "2. Proposer des prix plus compétitifs" size 15 color "#ffffff" yalign 0.5 xpos 210

                # 3. Améliorer la qualité des fruits et légumes
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q3_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q3_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q3_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q3_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "3. Améliorer la qualité des fruits et légumes" size 15 color "#ffffff" yalign 0.5 xpos 210

                # 4. Proposer une plus grande variété de produits
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q4_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q4_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q4_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q4_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "4. Proposer une plus grande variété de produits" size 15 color "#ffffff" yalign 0.5 xpos 210

                # 5. Développer une offre bio et vrac
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q5_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q5_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q5_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q5_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "5. Développer une offre bio et vrac" size 15 color "#ffffff" yalign 0.5 xpos 210

                # 6. Mettre en place des services numériques
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q6_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q6_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q6_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q6_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "6. Mettre en place des services numériques (commande en ligne, Click & Collect, livraison)" size 14 color "#ffffff" yalign 0.5 xpos 210

                # 7. Améliorer la gestion des stocks
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q7_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q7_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q7_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q7_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "7. Améliorer la gestion des stocks (ruptures et dates de péremption)" size 14 color "#ffffff" yalign 0.5 xpos 210

                # 8. Mieux respecter les horaires annoncés
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q8_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q8_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q8_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q8_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "8. Mieux respecter les horaires annoncés" size 15 color "#ffffff" yalign 0.5 xpos 210

                # 9. Fluidifier le passage en caisse
                fixed:
                    xsize 1050
                    ysize 36
                    button:
                        action VariableInputValue("ch3_ex5_q9_ia1").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 0 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q9_ia1") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    button:
                        action VariableInputValue("ch3_ex5_q9_ia2").Toggle()
                        background Frame(Solid("#2F4560"), 6, 6)
                        padding (4, 2)
                        xpos 100 yalign 0.5 xsize 90 ysize 34
                        input value VariableInputValue("ch3_ex5_q9_ia2") length 8 color "#ffffff" size 17 align (0.5, 0.5)
                    text "9. Fluidifier le passage en caisse" size 15 color "#ffffff" yalign 0.5 xpos 210

            null height 10
            
            hbox:
                spacing 30
                xalign 0.5
                
                textbutton "Recommencer":
                    action [
                        SetVariable("ch3_ex5_q1_ia1", ""), SetVariable("ch3_ex5_q1_ia2", ""),
                        SetVariable("ch3_ex5_q2_ia1", ""), SetVariable("ch3_ex5_q2_ia2", ""),
                        SetVariable("ch3_ex5_q3_ia1", ""), SetVariable("ch3_ex5_q3_ia2", ""),
                        SetVariable("ch3_ex5_q4_ia1", ""), SetVariable("ch3_ex5_q4_ia2", ""),
                        SetVariable("ch3_ex5_q5_ia1", ""), SetVariable("ch3_ex5_q5_ia2", ""),
                        SetVariable("ch3_ex5_q6_ia1", ""), SetVariable("ch3_ex5_q6_ia2", ""),
                        SetVariable("ch3_ex5_q7_ia1", ""), SetVariable("ch3_ex5_q7_ia2", ""),
                        SetVariable("ch3_ex5_q8_ia1", ""), SetVariable("ch3_ex5_q8_ia2", ""),
                        SetVariable("ch3_ex5_q9_ia1", ""), SetVariable("ch3_ex5_q9_ia2", "")
                    ]
                    text_size 22
                    text_color "#ffffff"
                    padding (18, 8)
                    background Frame("#F15A22", 8, 8)
                    hover_background Frame("#f47b4e", 8, 8)
                
                textbutton "Valider":
                    text_size 22
                    text_color "#ffffff"
                    padding (18, 8)
                    background Frame("#50B748", 8, 8)
                    hover_background Frame("#64c45c", 8, 8)
                    action Return("submit_ex5")




# Modal d'affichage des bonnes réponses pour Exercice 5
screen ch3_ex5_results_modal():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 960
        ysize 680
        padding (35, 25)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        
        vbox:
            spacing 10
            align (0.5, 0.5)
            
            text "Voici les bonnes réponses :" size 26 color "#F9A31A" bold True align (0.5, 0.0)
            
            null height 5
            
            vbox:
                spacing 8
                xalign 0.5
                
                fixed:
                    xsize 860 ysize 34
                    text "Moderniser le magasin :" size 16 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "5" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
                
                fixed:
                    xsize 860 ysize 34
                    text "Proposer des prix plus compétitifs :" size 16 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "5" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
                
                fixed:
                    xsize 860 ysize 34
                    text "Améliorer la qualité des fruits et légumes :" size 16 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "2" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
                
                fixed:
                    xsize 860 ysize 34
                    text "Proposer davantage de choix :" size 16 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "4" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
                
                fixed:
                    xsize 860 ysize 34
                    text "Développer une offre bio et vrac :" size 16 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "4" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
                
                fixed:
                    xsize 860 ysize 42
                    text "Mettre en place des services numériques (commande en ligne, Click &\nCollect, livraison) :" size 15 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "3" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
                
                fixed:
                    xsize 860 ysize 34
                    text "Améliorer la gestion des stocks (ruptures et dates de péremption) :" size 15 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "3" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
                
                fixed:
                    xsize 860 ysize 34
                    text "Mieux respecter les horaires annoncés :" size 16 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "3" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
                
                fixed:
                    xsize 860 ysize 34
                    text "Fluidifier le passage en caisse :" size 16 color "#ffffff" bold True yalign 0.5 xpos 0
                    text "2" size 18 color "#F9A31A" bold True yalign 0.5 xpos 800
            
            null height 15
            
            textbutton "Fermer":
                align (0.5, 1.0)
                text_size 22
                text_color "#ffffff"
                padding (20, 8)
                background Frame("#F15A22", 8, 8)
                hover_background Frame("#f47b4e", 8, 8)
                action Return("close_ex5_results")




# ----------------------------------------------------------------------
# EXERCICE 5 : CATÉGORISATION DES ACTIONS (COURT / MOYEN / LONG TERME)
# ----------------------------------------------------------------------
screen ch3_action_categorization_screen():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 1200
        ysize 820
        padding (25, 20)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        
        vbox:
            spacing 15
            align (0.5, 0.5)
            
            text "🎯 Exercice 5 : Plan d'Action Stratégique" size 28 color "#F9A31A" bold True align (0.5, 0.0)
            text "Classez les 9 actions selon l'échéance appropriée :" size 20 color "#ffffff" align (0.5, 0.0)
            
            null height 10
            
            hbox:
                spacing 20
                xalign 0.5
                
                # Colonne Court Terme
                frame:
                    xsize 360 ysize 520 padding (15, 15) background Frame(Solid("#2F4560"), 8, 8)
                    vbox:
                        spacing 10
                        text "⏱️ Court Terme\n(1 à 6 mois)" size 20 color "#50B748" bold True align (0.5, 0.0) text_align 0.5
                        null height 10
                        text "• Revoir l'organisation des rayons" size 16 color "#ffffff"
                        text "• Élargir la gamme des produits très demandés" size 16 color "#ffffff"
                        text "• Former les employés à l'accueil client" size 16 color "#ffffff"
                
                # Colonne Moyen Terme
                frame:
                    xsize 360 ysize 520 padding (15, 15) background Frame(Solid("#2F4560"), 8, 8)
                    vbox:
                        spacing 10
                        text "📅 Moyen Terme\n(6 mois à 1 an)" size 20 color "#ff9800" bold True align (0.5, 0.0) text_align 0.5
                        null height 10
                        text "• Négocier avec de nouveaux fournisseurs" size 16 color "#ffffff"
                        text "• Développer un programme de fidélité" size 16 color "#ffffff"
                        text "• Moderniser le site Internet" size 16 color "#ffffff"
                
                # Colonne Long Terme
                frame:
                    xsize 360 ysize 520 padding (15, 15) background Frame(Solid("#2F4560"), 8, 8)
                    vbox:
                        spacing 10
                        text "🚀 Long Terme\n(1 an à 3 ans)" size 20 color "#2196f3" bold True align (0.5, 0.0) text_align 0.5
                        null height 10
                        text "• Rénover entièrement le magasin" size 16 color "#ffffff"
                        text "• Développer un service de livraison" size 16 color "#ffffff"
                        text "• Repositionner l'image de la supérette" size 16 color "#ffffff"
            
            null height 15
            
            textbutton "Valider":
                align (0.5, 1.0)
                text_size 24
                text_color "#ffffff"
                padding (20, 10)
                background Frame("#50B748", 8, 8)
                hover_background Frame("#64c45c", 8, 8)
                action Return("actions_complete")


default ch3_selected_priorities = []

init python:
    def toggle_priority_choice(choice_text):
        if choice_text in store.ch3_selected_priorities:
            store.ch3_selected_priorities.remove(choice_text)
        else:
            if len(store.ch3_selected_priorities) < 3:
                store.ch3_selected_priorities.append(choice_text)
        renpy.restart_interaction()

# ----------------------------------------------------------------------
# EXERCICE 6 : DÉFINIR LES PRIORITÉS (3 CHOIX)
# ----------------------------------------------------------------------
screen ch3_priority_ranking_screen():
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 1150
        ysize 840
        padding (30, 25)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        
        vbox:
            spacing 12
            align (0.5, 0.5)
            
            text "Construire un plan d’action : 1) Définir les priorités" size 26 color "#F9A31A" bold True align (0.5, 0.0)
            text "Parmi les axes d’amélioration suivants, sélectionne les trois que tu traiterais en priorité." size 18 color "#ffffff" align (0.5, 0.0)
            
            null height 6
            
            vbox:
                spacing 8
                xalign 0.5
                
                $ priorities_list = [
                    "Rénover le magasin",
                    "Proposer des prix plus compétitifs",
                    "Améliorer la qualité des fruits et légumes",
                    "Proposer une plus grande variété de produits",
                    "Développer une offre bio et vrac",
                    "Mettre en place des services numériques (commande en ligne, Click & Collect, livraison)",
                    "Améliorer la gestion des stocks (ruptures et dates de péremption)",
                    "Mieux respecter les horaires annoncés",
                    "Fluidifier le passage en caisse"
                ]
                
                for item in priorities_list:
                    $ is_sel = item in ch3_selected_priorities
                    button:
                        xsize 720
                        ysize 44
                        padding (15, 6)
                        action Function(toggle_priority_choice, item)
                        if is_sel:
                            background Frame(Solid("#50B748"), 6, 6)

                        else:
                            background Frame(Solid("#2F4560"), 6, 6)
                            hover_background Frame(Solid("#354e6c"), 6, 6)
                        
                        text item size 16 color "#ffffff" align (0.5, 0.5) text_align 0.5

            null height 15
            
            hbox:
                spacing 30
                xalign 0.5
                
                textbutton "Recommencer":
                    action SetVariable("ch3_selected_priorities", [])
                    text_size 22
                    text_color "#ffffff"
                    padding (20, 10)
                    background Frame("#F15A22", 8, 8)
                    hover_background Frame("#f47b4e", 8, 8)
                
                textbutton "Valider":
                    text_size 22
                    text_color "#ffffff"
                    padding (20, 10)
                    background Frame("#50B748", 8, 8)
                    hover_background Frame("#64c45c", 8, 8)
                    if len(ch3_selected_priorities) == 3:
                        action Return("priority_complete")
                    else:
                        action NullAction()



# Screen de notification d'application débloquée
screen ch3_app_unlocked_modal(icon_img, app_name_text):
    modal True
    
    frame:
        align (0.5, 0.5)
        xsize 650
        ysize 420
        padding (30, 25)
        background Frame("assets/ui/popup_bg_generic.png", 25, 25)

        
        vbox:
            spacing 18
            align (0.5, 0.5)
            
            text "📱 NOUVELLE APPLICATION !" size 26 color "#F9A31A" bold True align (0.5, 0.0)
            
            add Transform(icon_img, xysize=(120, 120)) align (0.5, 0.5)

            
            text "Tu obtiens [app_name_text]" size 20 color "#ffffff" align (0.5, 0.5) text_align 0.5 bold True
            
            null height 10
            
            textbutton "Continuer":
                align (0.5, 1.0)
                text_size 22
                text_color "#ffffff"
                padding (22, 10)
                background Frame("#F15A22", 8, 8)
                hover_background Frame("#f47b4e", 8, 8)
                action Return("close_app_unlocked")


