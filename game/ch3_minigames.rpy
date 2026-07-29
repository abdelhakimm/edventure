# ---------- MINI-JEUX & EXERCICES PÉDAGOGIQUES DU CHAPITRE 3 ----------

# ----------------------------------------------------------------------
# EXERCICE 1 : ANALYSE QUANTITATIVE EXCEL
# ----------------------------------------------------------------------
screen ch3_excel_quiz_1_screen():
    modal True
    add "#000000dd"
    
    frame:
        align (0.5, 0.5)
        xsize 900
        ysize 720
        padding (30, 30)
        background "#1a1a2eee"
        
        vbox:
            spacing 15
            align (0.5, 0.5)
            
            text "📊 Exercice 1 : Analyse Quantitative Excel" size 30 color "#ffeb3b" bold True align (0.5, 0.0) outlines [(2, "#000000", 0, 0)]
            text "Consultez le fichier avis_superette.xls et répondez aux questions :" size 20 color "#cccccc" align (0.5, 0.0)
            
            hbox:
                spacing 20
                xalign 0.5
                textbutton "📥 Télécharger avis_superette.xlsx":
                    text_size 20
                    text_color "#ffeb3b"
                    action Function(download_file_web, "assets/Chapitre 03/4_Formation/avis_superette.xlsx", "avis_superette.xlsx")
                textbutton "📥 Télécharger avis_superette.csv":
                    text_size 20
                    text_color "#ffeb3b"
                    action Function(download_file_web, "assets/Chapitre 03/4_Formation/avis_superette.csv", "avis_superette.csv")
            
            null height 10
            
            grid 2 6:
                spacing 15
                xalign 0.5
                
                text "1. Combien d'avis contient ce fichier ?" size 20 color "#ffffff"
                input default "100" value VariableInputValue("ch3_excel_q1_ans") length 10 color "#4caf50"
                
                text "2. Combien d'avis ont 4 ou 5 étoiles ?" size 20 color "#ffffff"
                input default "57" value VariableInputValue("ch3_excel_q2_ans") length 10 color "#4caf50"
                
                text "3. Combien d'avis ont 1 ou 2 étoiles ?" size 20 color "#ffffff"
                input default "26" value VariableInputValue("ch3_excel_q3_ans") length 10 color "#4caf50"
                
                text "4. Quel est l'avis le plus récent ?" size 20 color "#ffffff"
                input default "29/06/2026" value VariableInputValue("ch3_excel_q4_ans") length 10 color "#4caf50"
                
                text "5. Quel est l'avis le plus ancien ?" size 20 color "#ffffff"
                input default "12/04/2016" value VariableInputValue("ch3_excel_q5_ans") length 10 color "#4caf50"
                
                text "6. Quelle est la note moyenne ?" size 20 color "#ffffff"
                input default "3.48" value VariableInputValue("ch3_excel_q6_ans") length 10 color "#4caf50"
            
            null height 20
            
            textbutton "✔ Valider les réponses":
                align (0.5, 1.0)
                text_size 26
                text_color "#ffffff"
                action Return("submit_excel_quiz")


# Modal d'affichage des bons résultats d'Excel
screen ch3_excel_results_modal():
    modal True
    add "#000000ee"
    
    frame:
        align (0.5, 0.5)
        xsize 700
        ysize 480
        padding (30, 30)
        background "#0f3460"
        
        vbox:
            spacing 15
            align (0.5, 0.5)
            
            text "✅ Voici les bonnes réponses !" size 28 color "#4caf50" bold True align (0.5, 0.0)
            
            null height 10
            
            text "• Total des avis : 100" size 22 color "#ffffff"
            text "• Avis 4-5 étoiles (positifs) : 57" size 22 color "#ffffff"
            text "• Avis 1-2 étoiles (négatifs) : 26" size 22 color "#ffffff"
            text "• Avis le plus récent : 29/06/2026" size 22 color "#ffffff"
            text "• Avis le plus ancien : 12/04/2016" size 22 color "#ffffff"
            text "• Note moyenne calculée : 3.48 / 5" size 22 color "#ffffff"
            
            null height 20
            
            textbutton "Continuer":
                align (0.5, 1.0)
                text_size 26
                action Return("close_results")


# ----------------------------------------------------------------------
# EXERCICE 2 : ARBRE DE DÉCISION (INTERACTIF)
# ----------------------------------------------------------------------
default tree_slot_1 = None
default tree_slot_2 = None
default tree_slot_3 = None
default tree_error = False

init python:
    def reset_tree_slots():
        store.tree_slot_1 = None
        store.tree_slot_2 = None
        store.tree_slot_3 = None
        store.tree_error = False

    def select_tree_rule(rule_id):
        store.tree_error = False
        if store.tree_slot_1 is None:
            store.tree_slot_1 = rule_id
        elif store.tree_slot_2 is None and store.tree_slot_1 != rule_id:
            store.tree_slot_2 = rule_id
        elif store.tree_slot_3 is None and store.tree_slot_1 != rule_id and store.tree_slot_2 != rule_id:
            store.tree_slot_3 = rule_id

screen ch3_decision_tree_screen():
    modal True
    add "#000000ee"
    
    frame:
        align (0.5, 0.5)
        xsize 1240
        ysize 850
        padding (25, 15)
        background "#0f172a"
        
        vbox:
            spacing 8
            align (0.5, 0.0)
            
            text "Exercice 2 : Construction de l'Arbre de Décision Binaire" size 26 color "#ffeb3b" bold True align (0.5, 0.0)
            text "Construisez l'arbre de décision en plaçant les 3 règles dans l'ordre logique :" size 16 color "#94a3b8" align (0.5, 0.0)
            
            null height 4
            
            # --- CANVAS ARBRE BINAIRE EN CASCADE ---
            fixed:
                xsize 1180
                ysize 360
                xalign 0.5
                
                # Racine Entrée
                frame:
                    xpos 250 ypos 0 xsize 220 ysize 32 padding (4, 4) background "#1e293b"
                    text "Avis Client Entrant" size 14 color "#f8fafc" align (0.5, 0.5) bold True
                
                text "↓" size 16 color "#64748b" xpos 350 ypos 32
                
                # --- NIVEAU 1 (QUESTION 1) ---
                button:
                    xpos 120 ypos 48 xsize 480 ysize 50 padding (6, 6)
                    if tree_slot_1 is None:
                        background "#1e293b88"
                        text "Question 1 : Cliquez sur la 1ère règle ci-dessous" size 14 color "#94a3b8" align (0.5, 0.5)
                    else:
                        background "#1e293b"
                        hover_background "#991b1b"
                        action SetVariable("tree_slot_1", None)
                        if tree_slot_1 == "comment":
                            text "1. L'avis contient-il un commentaire ?" size 14 color "#4ade80" align (0.5, 0.5) bold True
                        elif tree_slot_1 == "date":
                            text "1. L'avis est-il récent (< 5 ans) ?" size 14 color "#fbbf24" align (0.5, 0.5) bold True
                        elif tree_slot_1 == "detail":
                            text "1. L'avis est-il suffisamment détaillé ?" size 14 color "#38bdf8" align (0.5, 0.5) bold True
                
                # Flèches Branche 1
                text "↙ Non" size 13 color "#f97316" bold True xpos 70 ypos 102
                text "↘ Oui" size 13 color "#22c55e" bold True xpos 460 ypos 102
                
                # Feuille Non 1
                frame:
                    xpos 10 ypos 122 xsize 160 ysize 44 padding (4, 4) background "#451a03"
                    text "Ignorer" size 14 color "#f8fafc" align (0.5, 0.5) bold True
                
                # --- NIVEAU 2 (QUESTION 2) ---
                button:
                    xpos 340 ypos 122 xsize 480 ysize 50 padding (6, 6)
                    if tree_slot_2 is None:
                        background "#1e293b88"
                        text "Question 2 : Cliquez sur la 2ème règle ci-dessous" size 14 color "#94a3b8" align (0.5, 0.5)
                    else:
                        background "#1e293b"
                        hover_background "#991b1b"
                        action SetVariable("tree_slot_2", None)
                        if tree_slot_2 == "comment":
                            text "2. L'avis contient-il un commentaire ?" size 14 color "#4ade80" align (0.5, 0.5) bold True
                        elif tree_slot_2 == "date":
                            text "2. L'avis est-il récent (< 5 ans) ?" size 14 color "#fbbf24" align (0.5, 0.5) bold True
                        elif tree_slot_2 == "detail":
                            text "2. L'avis est-il suffisamment détaillé ?" size 14 color "#38bdf8" align (0.5, 0.5) bold True

                # Flèches Branche 2
                text "↙ Non" size 13 color "#f97316" bold True xpos 290 ypos 176
                text "↘ Oui" size 13 color "#22c55e" bold True xpos 680 ypos 176
                
                # Feuille Non 2
                frame:
                    xpos 230 ypos 196 xsize 160 ysize 44 padding (4, 4) background "#431407"
                    text "Faible priorité" size 14 color "#f8fafc" align (0.5, 0.5) bold True

                # --- NIVEAU 3 (QUESTION 3) ---
                button:
                    xpos 560 ypos 196 xsize 480 ysize 50 padding (6, 6)
                    if tree_slot_3 is None:
                        background "#1e293b88"
                        text "Question 3 : Cliquez sur la 3ème règle ci-dessous" size 14 color "#94a3b8" align (0.5, 0.5)
                    else:
                        background "#1e293b"
                        hover_background "#991b1b"
                        action SetVariable("tree_slot_3", None)
                        if tree_slot_3 == "comment":
                            text "3. L'avis contient-il un commentaire ?" size 14 color "#4ade80" align (0.5, 0.5) bold True
                        elif tree_slot_3 == "date":
                            text "3. L'avis est-il récent (< 5 ans) ?" size 14 color "#fbbf24" align (0.5, 0.5) bold True
                        elif tree_slot_3 == "detail":
                            text "3. L'avis est-il suffisamment détaillé ?" size 14 color "#38bdf8" align (0.5, 0.5) bold True

                # Flèches Branche 3
                text "↙ Non" size 13 color "#818cf8" bold True xpos 510 ypos 250
                text "↘ Oui" size 13 color "#22c55e" bold True xpos 900 ypos 250
                
                # Feuille Non 3
                frame:
                    xpos 450 ypos 270 xsize 160 ysize 54 padding (4, 4) background "#1e1b4b"
                    text "Peu exploitable" size 14 color "#f8fafc" align (0.5, 0.5) bold True

                # Feuille Finale (Oui 3 -> Retenu pour Analyse IA)
                frame:
                    xpos 640 ypos 270 xsize 520 ysize 54 padding (4, 4) background "#064e3b"
                    vbox:
                        align (0.5, 0.5)
                        text "CONSERVÉ POUR ANALYSE IA QUALITATIVE" size 14 color "#4ade80" bold True align (0.5, 0.5)
                        text "Classification : 1-2★ Négatif | 3★ Mitigé | 4-5★ Positif" size 12 color "#f8fafc" align (0.5, 0.5)

            null height 10
            
            # Zone de sélection des règles
            text "Sélectionnez les règles à placer dans l'arbre :" size 16 color "#ffeb3b" align (0.5, 0.0) bold True
            
            hbox:
                spacing 15
                xalign 0.5
                
                if tree_slot_1 != "comment" and tree_slot_2 != "comment" and tree_slot_3 != "comment":
                    textbutton "Présence d'un commentaire":
                        action Function(select_tree_rule, "comment")
                        text_size 15
                
                if tree_slot_1 != "date" and tree_slot_2 != "date" and tree_slot_3 != "date":
                    textbutton "Récence de l'avis (< 5 ans)":
                        action Function(select_tree_rule, "date")
                        text_size 15
                
                if tree_slot_1 != "detail" and tree_slot_2 != "detail" and tree_slot_3 != "detail":
                    textbutton "Niveau de détail":
                        action Function(select_tree_rule, "detail")
                        text_size 15

            if tree_error:
                text "Ordre incorrect ! D'abord le commentaire, puis la récence, puis le niveau de détail." size 15 color "#f87171" align (0.5, 0.0) bold True

            null height 6
            
            # Actions bas
            hbox:
                spacing 30
                xalign 0.5
                
                textbutton "🔄 Réinitialiser":
                    action Function(reset_tree_slots)
                    text_size 19
                    text_color "#f97316"
                
                if tree_slot_1 is not None and tree_slot_2 is not None and tree_slot_3 is not None:
                    if tree_slot_1 == "comment" and tree_slot_2 == "date" and tree_slot_3 == "detail":
                        textbutton "✔ Valider l'arbre de décision":
                            action Return("tree_complete")
                            text_size 21
                            text_color "#4ade80"
                            text_bold True
                    else:
                        textbutton "✔ Valider l'arbre de décision":
                            action SetVariable("tree_error", True)
                            text_size 21
                            text_color "#f87171"
                            text_bold True
                else:
                    textbutton "✔ Valider l'arbre de décision (Remplissez les 3 questions)":
                        action None
                        text_size 19
                        text_color "#64748b"


# ----------------------------------------------------------------------
# EXERCICE 3 : SÉLECTION DU PROMPT
# ----------------------------------------------------------------------
screen ch3_prompt_selection_screen():
    modal True
    add "#000000dd"
    
    frame:
        align (0.5, 0.5)
        xsize 1150
        ysize 780
        padding (30, 20)
        background "#1a1a2e"
        
        vbox:
            spacing 15
            align (0.5, 0.5)
            
            text "🤖 Exercice 3 : Sélection du Prompt optimal pour l'IA" size 28 color "#ffeb3b" bold True align (0.5, 0.0)
            text "Quel prompt appliquera correctement l'arbre de décision ?" size 20 color "#cccccc" align (0.5, 0.0)
            
            null height 10
            
            vbox:
                spacing 12
                xalign 0.5
                
                # Option A
                button:
                    xsize 1050 ysize 100 padding (15, 10) background "#16213e" hover_background "#0f3460"
                    action Return("prompt_A")
                    vbox:
                        text "❌ Prompt A (trop vague)" size 20 color "#f44336" bold True
                        text "« Analyse ce fichier Excel et dis-moi ce que pensent les clients. »" size 18 color "#ffffff"
                
                # Option B
                button:
                    xsize 1050 ysize 100 padding (15, 10) background "#16213e" hover_background "#0f3460"
                    action Return("prompt_B")
                    vbox:
                        text "⚠️ Prompt B (incomplet)" size 20 color "#ff9800" bold True
                        text "« Analyse tous les commentaires du fichier Excel et indique les principaux points forts et faibles. »" size 18 color "#ffffff"
                
                # Option C (Bonne réponse)
                button:
                    xsize 1050 ysize 140 padding (15, 10) background "#16213e" hover_background "#2e7d32"
                    action Return("prompt_C")
                    vbox:
                        text "✅ Prompt C (Recommandé)" size 20 color "#4caf50" bold True
                        text "« Analyse le fichier Excel. Ignore les avis sans commentaire. Considère comme moins prioritaires les avis datant de plus de 5 ans. Ignore les commentaires trop courts. Classe les avis (4-5★ positifs, 3★ mitigés, 1-2★ négatifs) et propose une synthèse. »" size 17 color "#ffffff"
                
                # Option D
                button:
                    xsize 1050 ysize 100 padding (15, 10) background "#16213e" hover_background "#0f3460"
                    action Return("prompt_D")
                    vbox:
                        text "❌ Prompt D (trop directif)" size 20 color "#f44336" bold True
                        text "« Analyse le fichier Excel et démontre que les clients trouvent les prix trop élevés. »" size 18 color "#ffffff"


# Modal de téléchargement du prompt.txt
screen ch3_download_prompt_modal():
    modal True
    add "#000000dd"
    
    frame:
        align (0.5, 0.5)
        xsize 800
        ysize 400
        padding (30, 30)
        background "#1a1a2e"
        
        vbox:
            spacing 20
            align (0.5, 0.5)
            
            text "📄 Document Prompt pour l'IA (prompt.txt)" size 26 color "#ffeb3b" bold True align (0.5, 0.0)
            text "Téléchargez le fichier texte contenant le prompt à copier-coller dans votre IA :" size 18 color "#cccccc" align (0.5, 0.0) text_align 0.5
            
            null height 10
            
            textbutton "📥 Télécharger prompt.txt":
                align (0.5, 0.5)
                text_size 24
                text_color "#ffeb3b"
                action Function(download_file_web, "assets/Chapitre 03/4_Formation/prompt.txt", "prompt.txt")
            
            null height 15
            
            textbutton "Continuer après téléchargement":
                align (0.5, 1.0)
                text_size 24
                action Return("prompt_downloaded")


# ----------------------------------------------------------------------
# EXERCICE 4 : COMPTAGE DES OCCURRENCES
# ----------------------------------------------------------------------
default occ_pts_forts = "40"
default occ_pts_faibles = "25"

screen ch3_occurrences_counter_screen():
    modal True
    add "#000000dd"
    
    frame:
        align (0.5, 0.5)
        xsize 800
        ysize 500
        padding (30, 30)
        background "#1b1b2f"
        
        vbox:
            spacing 20
            align (0.5, 0.5)
            
            text "📊 Exercice 4 : Occurrences des thèmes identifiés par l'IA" size 26 color "#ffeb3b" bold True align (0.5, 0.0)
            text "Indiquez le nombre d'occurrences pour chaque catégorie :" size 20 color "#cccccc" align (0.5, 0.0)
            
            null height 10
            
            grid 2 2:
                spacing 25
                xalign 0.5
                
                text "Nombre d'occurrences Points Forts :" size 22 color "#4caf50"
                input default "40" value VariableInputValue("occ_pts_forts") length 10 color "#ffffff"
                
                text "Nombre d'occurrences Points Faibles :" size 22 color "#f44336"
                input default "25" value VariableInputValue("occ_pts_faibles") length 10 color "#ffffff"
            
            null height 20
            
            textbutton "✔ Valider les occurrences":
                align (0.5, 1.0)
                text_size 26
                text_color "#ffffff"
                action Return("submit_occurrences")


# ----------------------------------------------------------------------
# EXERCICE 5 : CATÉGORISATION DES ACTIONS (COURT / MOYEN / LONG TERME)
# ----------------------------------------------------------------------
screen ch3_action_categorization_screen():
    modal True
    add "#000000dd"
    
    frame:
        align (0.5, 0.5)
        xsize 1200
        ysize 820
        padding (25, 20)
        background "#10101e"
        
        vbox:
            spacing 15
            align (0.5, 0.5)
            
            text "🎯 Exercice 5 : Plan d'Action Stratégique" size 28 color "#ffeb3b" bold True align (0.5, 0.0)
            text "Classez les 9 actions selon l'échéance appropriée :" size 20 color "#cccccc" align (0.5, 0.0)
            
            null height 10
            
            hbox:
                spacing 20
                xalign 0.5
                
                # Colonne Court Terme
                frame:
                    xsize 360 ysize 520 padding (15, 15) background "#1e272c"
                    vbox:
                        spacing 10
                        text "⏱️ Court Terme\n(1 à 6 mois)" size 20 color "#4caf50" bold True align (0.5, 0.0) text_align 0.5
                        null height 10
                        text "• Revoir l'organisation des rayons" size 16 color "#ffffff"
                        text "• Élargir la gamme des produits très demandés" size 16 color "#ffffff"
                        text "• Former les employés à l'accueil client" size 16 color "#ffffff"
                
                # Colonne Moyen Terme
                frame:
                    xsize 360 ysize 520 padding (15, 15) background "#1e272c"
                    vbox:
                        spacing 10
                        text "📅 Moyen Terme\n(6 mois à 1 an)" size 20 color "#ff9800" bold True align (0.5, 0.0) text_align 0.5
                        null height 10
                        text "• Négocier avec de nouveaux fournisseurs" size 16 color "#ffffff"
                        text "• Développer un programme de fidélité" size 16 color "#ffffff"
                        text "• Moderniser le site Internet" size 16 color "#ffffff"
                
                # Colonne Long Terme
                frame:
                    xsize 360 ysize 520 padding (15, 15) background "#1e272c"
                    vbox:
                        spacing 10
                        text "🚀 Long Terme\n(1 an à 3 ans)" size 20 color "#2196f3" bold True align (0.5, 0.0) text_align 0.5
                        null height 10
                        text "• Rénover entièrement le magasin" size 16 color "#ffffff"
                        text "• Développer un service de livraison" size 16 color "#ffffff"
                        text "• Repositionner l'image de la supérette" size 16 color "#ffffff"
            
            null height 15
            
            textbutton "✔ Valider le Plan d'Action":
                align (0.5, 1.0)
                text_size 26
                text_color "#ffffff"
                action Return("actions_complete")


# ----------------------------------------------------------------------
# EXERCICE 6 : PRIORISATION DES ACTIONS
# ----------------------------------------------------------------------
screen ch3_priority_ranking_screen():
    modal True
    add "#000000dd"
    
    frame:
        align (0.5, 0.5)
        xsize 900
        ysize 600
        padding (30, 30)
        background "#16213e"
        
        vbox:
            spacing 20
            align (0.5, 0.5)
            
            text "⭐ Exercice 6 : Classement par Ordre de Priorité" size 28 color "#ffeb3b" bold True align (0.5, 0.0)
            text "Classez les actions de chaque catégorie par ordre de priorité :" size 20 color "#cccccc" align (0.5, 0.0)
            
            null height 10
            
            vbox:
                spacing 12
                xalign 0.5
                text "1. Priorité N°1 : Réorganisation rapide des rayons et accueil client" size 20 color "#ffffff"
                text "2. Priorité N°2 : Négociation fournisseurs et programme de fidélité" size 20 color "#ffffff"
                text "3. Priorité N°3 : Rénovation globale et nouveau repositionnement" size 20 color "#ffffff"
            
            null height 20
            
            textbutton "✔ Finaliser la Priorisation":
                align (0.5, 1.0)
                text_size 26
                text_color "#ffffff"
                action Return("priority_complete")
