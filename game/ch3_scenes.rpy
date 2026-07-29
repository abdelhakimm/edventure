# ---------- CHAPITRE 3 - SCÈNES 1 À 4 ----------

# ----------------------------------------------------------------------
# SCÈNE 1 : RETOUR DANS LA CHAMBRE & CUISINE
# ----------------------------------------------------------------------
label ch3_scene_1:

    # 1. Animation de transition depuis le voyage dans le temps
    stop music fadeout 0.5

    scene bg bedroom_daylight

    # Son de transition retour dans le temps
    play sound sound_back_from_time_travel
    
    # Vidéo de retour à la chambre de jour
    $ renpy.movie_cutscene("assets/Chapitre 03/1_Cuisine/animation_back_to_bedroom_daylight.webm")

    # Réinitialisation des variables de la scène
    $ ch3_phone_called = False
    $ ch3_radio_played = False
    $ ch3_in_kitchen = False
    $ ch3_pc_attempted = False
    $ ch3_journal_read = False

    # Affichage de la chambre
    scene bg bedroom_daylight

    # Dialogue initial du joueur
    voice "assets/voices/player_male/chapitre_3/player_m_chap3_1.ogg"
    n "Quel voyage !{nw}"

    # Sonnerie de téléphone
    play sound phone_ring loop

    # Boucle principale d'interaction dans la chambre
    label .bedroom_loop:
        scene bg bedroom_daylight
        show pc_chambre_day at pc_chambre_position zorder 1
        show radio_day at radio_position zorder 1
        call screen ch3_bedroom_clicks

        if _return == "father_call":
            stop sound
            $ ch3_phone_called = True
            
            show superphone_wallpaper zorder 100
            show father talk at father_in_phone zorder 101
            show superphone_frame zorder 102
            with dissolve

            voice "assets/voices/father/chapitre_3/father_chap3_1.ogg"
            father "Euh… Excuse-moi de te déranger, mais est-ce que tu peux passer à la supérette, s'il te plaît ? J'aurais besoin de te parler...{nw}"

            voice "assets/voices/player_male/chapitre_3/player_m_chap3_2.ogg"
            n "Oui, bien sûr… Je pars tout de suite.{nw}"

            voice "assets/voices/father/chapitre_3/father_chap3_2.ogg"
            father "Très bien, à tout à l’heure !{nw}"

            hide father
            hide superphone_frame
            hide superphone_wallpaper
            with dissolve

            jump .bedroom_loop

        elif _return == "open_phone":
            call screen ch3_superphone_screen

            if _return == "map":
                jump ch3_scene_2
            else:
                jump .bedroom_loop

        elif _return == "radio":
            play music soundtrack_radio_v2
            
            v "À quoi sert vraiment l'exigence ?"
            v "Pourquoi on souhaite être excellents ?"
            v "Stop, ça y est, j'arrête de penser, j'vais marcher,"
            v "Stop, allez, j'arrête d'me presser,"
            v "J'arrête de penser, j'vais marcher, j'vais sourire,"
            v "Et si on cherchait juste à vivre"
            v "Au lieu de courir pour survivre ?"
            v "Les chapitres s’effacent trop vite,"
            v "Et laissent des traces qu’on évite."
            
            jump .bedroom_loop

        elif _return == "pc":
            call screen ch3_pc_password_screen
            
            voice audio.a_voice_chap3_1
            v "Aïe, aïe, aïe, vous n’avez pas donné le mot magique."
            
            jump .bedroom_loop

        elif _return == "kitchen":
            jump .kitchen_room

    label .kitchen_room:
        scene bg kitchen_empty with dissolve
        play music soundtrack_empty_room loop
        
        call screen ch3_kitchen_screen

        if _return == "read_journal":
            call screen ch3_newspaper_modal
            $ ch3_journal_read = True
            $ ch3_journal_in_inventory = True
            
            "Le journal a été ajouté à votre inventaire."
            
            voice audio.a_voice_chap3_2
            v "Une belle photo de famille…{nw}"
            
            voice "assets/voices/player_male/chapitre_3/player_m_chap3_2b.ogg"
            n "Qu'est-ce que tu veux dire ?{nw}"
            
            v "…{nw}"
            
            voice "assets/voices/player_male/chapitre_3/player_m_chap3_2c.ogg"
            n "Pourquoi tu ne réponds pas quand je te parle ?{nw}"
            
            voice audio.a_voice_chap3_3
            v "Certaines réponses ne se dévoilent qu'à celles et ceux qui osent les chercher.{nw}"
            
            jump .kitchen_room

        elif _return == "back_to_bedroom":
            stop music fadeout 0.5
            jump .bedroom_loop


# ----------------------------------------------------------------------
# SCÈNE 2 : CARTE DE LA VILLE (MINDVENTURE)
# ----------------------------------------------------------------------
label ch3_scene_2:
    play music soundtrack_map loop
    
    call screen ch3_map_screen

    if _return == "go_home":
        stop music fadeout 0.5
        jump ch3_scene_1
    elif _return == "go_superette":
        stop music fadeout 0.5
        jump ch3_scene_3


# ----------------------------------------------------------------------
# SCÈNE 3 : DEVANT LA SUPÉRETTE
# ----------------------------------------------------------------------
label ch3_scene_3:
    scene bg superette_day with dissolve
    play music soundtrack_urban_traffic loop

    show father talk at center

    voice "assets/voices/father/chapitre_3/father_chap3_3.ogg"
    father "Tu vois cette supérette ?{nw}"

    voice "assets/voices/player_male/chapitre_3/player_m_chap3_3.ogg"
    n "Bah oui, c’est la tienne, j'y ai passé la moitié de mon enfance.{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_4.ogg"
    father "Justement… Je ne t’en ai jamais vraiment parlé, mais les affaires ne vont vraiment pas bien depuis quelque temps.{nw}"

    voice "assets/voices/player_male/chapitre_3/player_m_chap3_4.ogg"
    n "Comment ça ?{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_5.ogg"
    father "Les ventes baissent… Chaque mois, j’ai un peu plus de mal à joindre les deux bouts.{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_6.ogg"
    father "Et pour être totalement transparent avec toi, je me demande comment je vais payer le loyer… et surtout comment je vais pouvoir financer tes études et celles de ta sœur.{nw}"

    voice "assets/voices/player_male/chapitre_3/player_m_chap3_5.ogg"
    n "Pourtant, il y a toujours du monde dans le magasin…{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_7.ogg"
    father "Oui, mais beaucoup moins qu'avant, et avoir du passage ne veut pas forcément dire faire du chiffre d’affaires.{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_8.ogg"
    father "Certains clients achètent moins qu’avant, d’autres repartent les mains vides…{nw}"

    # Boucle de questions obligatoires
    $ ch3_superette_q1 = False
    $ ch3_superette_q2 = False

    label .father_questions_loop:
        menu:
            "Tu as demandé ce que veulent les clients ?" if not ch3_superette_q1:
                $ ch3_superette_q1 = True
                voice "assets/voices/player_male/chapitre_3/player_m_chap3_6a.ogg"
                n "Tu as demandé ce que veulent les clients ?{nw}"
                
                voice "assets/voices/father/chapitre_3/father_chap3_9a.ogg"
                father "Oui, certains me disent que tout va bien. D'autres me disent que les prix sont trop élevés. D'autres encore me disent qu’ils trouvent tout ce qu'ils cherchent, et d’autres non !{nw}"
                
                voice "assets/voices/father/chapitre_3/father_chap3_9b.ogg"
                father "Au final, je ne sais plus quoi penser. Parfois, je me demande si je ne passe pas à côté de quelque chose.{nw}"
                
                jump .father_questions_loop

            "Comment expliques-tu cette situation ?" if not ch3_superette_q2:
                $ ch3_superette_q2 = True
                voice "assets/voices/player_male/chapitre_3/player_m_chap3_6b.ogg"
                n "Comment expliques-tu cette situation ?{nw}"
                
                voice "assets/voices/father/chapitre_3/father_chap3_10a.ogg"
                father "Les charges augmentent… La concurrence est plus forte, les grandes surfaces cassent les prix et les clients commandent sur Internet.{nw}"
                
                voice "assets/voices/father/chapitre_3/father_chap3_10b.ogg"
                father "Et moi, j'ai l'impression de courir dans tous les sens sans réussir à améliorer la situation…{nw}"
                
                jump .father_questions_loop

    voice "assets/voices/player_male/chapitre_3/player_m_chap3_7.ogg"
    n "Et tu n’as aucun moyen de savoir ce que pensent réellement les clients ?{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_11.ogg"
    father "Peut-être à partir des avis laissés par les clients sur Internet… mais il y en a trop. Franchement, je n’ai ni le temps ni l’énergie de tous les lire.{nw}"

    voice "assets/voices/player_male/chapitre_3/player_m_chap3_8.ogg"
    n "Ça me fait penser qu’une amie m’a parlé d’une formation gratuite chez MindForma sur l’intelligence artificielle.{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_12.ogg"
    father "Une formation sur l’intelligence artificielle ? Alors que je n’arrive déjà pas à faire fonctionner une machine à café…{nw}"

    voice "assets/voices/player_male/chapitre_3/player_m_chap3_9.ogg"
    n "Justement, ce n’est pas toi qui suivrais la formation, mais moi !{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_13.ogg"
    father "Si tu penses que ça peut aider, vas-y. De toute façon, on n’a plus grand-chose à perdre...{nw}"

    hide father with dissolve
    stop music fadeout 0.5

    # Direction vers le centre de formation
    jump ch3_scene_4


# ----------------------------------------------------------------------
# SCÈNE 4 : AU CENTRE DE FORMATION MINDFORMA
# ----------------------------------------------------------------------
label ch3_scene_4:
    scene bg training_center with dissolve
    play music soundtrack_classroom loop

    show trainer talk at trainer_pos with dissolve

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_1.ogg"
    trainer "Connaissez-vous le point commun entre une canne, des lunettes et une intelligence artificielle ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_2.ogg"
    trainer "Ces outils nous permettent de faire des choses que nous ne pourrions pas faire seuls.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_3.ogg"
    trainer "Une canne aide à avancer, les lunettes permettent de mieux voir, et une intelligence artificielle aide à traiter l'information.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_4.ogg"
    trainer "Ces outils ne nous remplacent pas. Ils augmentent simplement nos capacités.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_5.ogg"
    trainer "Et aujourd'hui, nous allons justement découvrir comment utiliser l'intelligence artificielle dans le monde de l'entreprise.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_6.ogg"
    trainer "Dans toutes les entreprises, nous pensons connaître nos clients. Nous sommes convaincus de comprendre leurs attentes, ce qu'ils apprécient… et pourquoi ils choisissent, ou non, d'acheter chez nous.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_7.ogg"
    trainer "Cela se traduit au quotidien par des affirmations comme : « Ce que les clients apprécient le plus chez nous, c'est notre accueil et la qualité de nos produits. » Ou encore : « S'ils n'achètent pas, c'est parce que nous sommes trop chers ou parce que notre offre ne répond pas à leurs attentes. »{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_8.ogg"
    trainer "Ce sont peut-être des faits. Ou peut-être simplement des impressions. Mais comment en être certain ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_9.ogg"
    trainer "Ces affirmations reposent souvent sur quelques expériences marquantes plutôt que sur une analyse de l'ensemble des retours clients.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_10.ogg"
    trainer "Et le problème, c'est que notre intuition peut nous induire en erreur.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_11.ogg"
    trainer "Alors, comment prendre de bonnes décisions ? Quels éléments faut-il observer ? Et comment les analyser ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_12.ogg"
    trainer "Pour répondre à ces questions, nous allons commencer par étudier les avis laissés sur Internet par les clients de ton entreprise.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_13.ogg"
    trainer "Tout d’abord, télécharge le fichier Excel contenant les avis clients de la supérette (avis_superette.xls).{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_14.ogg"
    trainer "Ouvre ce fichier dans Excel, puis utilise les filtres pour répondre aux questions.{nw}"

    # Lancement du Quiz Excel
    call screen ch3_excel_quiz_1_screen
    call screen ch3_excel_results_modal

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_15.ogg"
    trainer "Tu viens de réaliser une première analyse des données en calculant plusieurs indicateurs à partir des avis clients.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_16.ogg"
    trainer "Mais pour comprendre ce que pensent réellement les clients et orienter la stratégie de l'entreprise, il faut aussi réaliser une analyse qualitative en lisant leurs commentaires.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_17.ogg"
    trainer "Ton fichier ne contient qu'une centaine d'avis. Pourtant, les lire, les comprendre et les analyser un par un demanderait déjà beaucoup de temps.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_18.ogg"
    trainer "Imagine maintenant une entreprise qui reçoit plusieurs centaines, voire plusieurs milliers de retours clients chaque mois. Une analyse manuelle deviendrait rapidement impossible.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_19.ogg"
    trainer "Tu comprends maintenant à quel point une analyse qualitative peut être longue et complexe ? C'est pourtant une étape essentielle pour éclairer la prise de décision.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_20.ogg"
    trainer "C'est là que l'intelligence artificielle devient intéressante.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_21.ogg"
    trainer "Elle ne va pas décider à notre place. En revanche, elle va nous aider à identifier plus rapidement les tendances, les points forts, les points faibles et les attentes des clients.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_22.ogg"
    trainer "Mais attention, une intelligence artificielle ne traite pas les commentaires comme un humain. Elle applique une série de règles pour sélectionner et analyser les informations.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_23.ogg"
    trainer "Avant d'analyser les avis, il faut d'abord définir quels commentaires sont exploitables. Un commentaire vide ou ancien n'a pas forcément la même pertinence qu'un commentaire récent et détaillé.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_24.ogg"
    trainer "Pour aider une intelligence artificielle à identifier les informations les plus significatives, nous allons construire un arbre de décision.{nw}"

    # Lancement de l'Arbre de Décision
    call screen ch3_decision_tree_screen

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_25.ogg"
    trainer "Parfait ! Tu viens de définir les règles pour que l'IA sélectionne les commentaires les plus exploitables avant de commencer son analyse.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_26.ogg"
    trainer "En informatique, la qualité des résultats dépend de la qualité des données analysées.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_27.ogg"
    trainer "Voyons maintenant ce qu'une intelligence artificielle est capable de produire à partir de ces commentaires.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_28.ogg"
    trainer "À ton avis, lequel de ces prompts permettra à l'IA d'appliquer correctement l'arbre de décision que tu viens de construire ?{nw}"

    # Lancement de la sélection du Prompt
    call screen ch3_prompt_selection_screen

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_29.ogg"
    trainer "Télécharge maintenant le document texte contenant le prompt (prompt.txt). Copie-colle ensuite son contenu dans une intelligence artificielle, joins le fichier Excel, puis lance l'analyse.{nw}"

    # Fenêtre de téléchargement du prompt.txt
    call screen ch3_download_prompt_modal

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_30.ogg"
    trainer "Comme tu peux le constater, les résultats sont différents de ceux obtenus lors de ta première analyse quantitative.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_31.ogg"
    trainer "L'intelligence artificielle a appliqué l'arbre de décision que tu as construit pour retenir uniquement les commentaires les plus exploitables.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_32.ogg"
    trainer "En améliorant la qualité des données analysées, on obtient des indicateurs plus représentatifs de la réalité.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_33.ogg"
    trainer "Maintenant il y a une question fondamentale : À partir de cette analyse, quelles actions recommanderais-tu pour améliorer la supérette ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_34.ogg"
    trainer "Pour répondre à cette question, indique tout d’abord le nombre d'occurrences de chacun des points forts et des points faibles identifiés.{nw}"

    # Occurrences
    call screen ch3_occurrences_counter_screen

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_35.ogg"
    trainer "L'intelligence artificielle t'a aidé à analyser les avis clients. Mais elle ne décide pas à ta place. C'est maintenant à toi de transformer cette analyse en plan d'action.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_36.ogg"
    trainer "À partir de ton analyse des points forts et des points faibles, plusieurs actions peuvent être envisagées. Classe les actions à court, moyen ou long terme.{nw}"

    # Catégorisation des Actions
    call screen ch3_action_categorization_screen

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_37.ogg"
    trainer "Pour terminer, classe les actions de chaque catégorie par ordre de priorité, de celle que tu mettrais en œuvre en premier à la dernière.{nw}"

    # Priorisation
    call screen ch3_priority_ranking_screen

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_38.ogg"
    trainer "Intéressant… Mais tu t'es appuyé uniquement sur les avis clients publiés sur Internet.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_39.ogg"
    trainer "Ils apportent des informations précieuses, mais ils ne sont pas nécessairement représentatifs de l'ensemble des clients de la supérette.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_40.ogg"
    trainer "Et surtout, cette analyse ne suffit pas, à elle seule, pour prendre une décision. Encore faut-il que l'entreprise ait les moyens et la volonté de mettre les solutions en œuvre.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_41.ogg"
    trainer "Autrement dit, tu ne sais pas encore si les actions que tu proposes sont réellement réalisables.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_42.ogg"
    trainer "L'entreprise dispose-t-elle du budget, des compétences et du temps nécessaires ? Et quels sont les risques ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_43.ogg"
    trainer "Une bonne décision ne repose jamais sur une seule source d'information. Avant d'agir, il faut aussi évaluer la faisabilité des différentes solutions en croisant les avis clients avec d'autres données.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_44.ogg"
    trainer "À toi maintenant de découvrir quelles informations il te manque encore pour prendre une décision éclairée.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_45.ogg"
    trainer "Ce sera tout pour la formation d'aujourd'hui. Reviens me voir lorsque tu seras prêt à approfondir ton analyse.{nw}"

    hide trainer with dissolve
    stop music fadeout 1.0

    scene black with dissolve
    
    # FIN DU CHAPITRE 3
    centered "{size=40}{color=#ffffff}FIN DU CHAPITRE 3{/color}{/size}"
    
    return
