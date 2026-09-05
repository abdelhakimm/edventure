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

    # Affichage de la chambre avec PC et Radio
    scene bg bedroom_daylight
    show pc_chambre_day at pc_chambre_position zorder 1
    show radio_day at radio_position zorder 1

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

            show father idle at father_in_phone zorder 101
            voice "assets/voices/player_male/chapitre_3/player_m_chap3_2.ogg"
            n "Oui, bien sûr… Je pars tout de suite.{nw}"

            show father talk at father_in_phone zorder 101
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
            elif _return == "time_travel":
                jump ch3_scene_timemachine
            elif _return == "inventory":
                call screen ch3_inventory_modal
                if _return == "read_journal_from_inv":
                    call screen ch3_newspaper_modal
                jump .bedroom_loop
            else:
                jump .bedroom_loop



        elif _return == "radio":
            show radio_allumee_day_anim zorder 2
            $ renpy.music.set_volume(1.0, channel='music')
            play music soundtrack_radio_v2 noloop volume 1.0
            
            "{cps=0}{i}À quoi sert vraiment l'exigence ?\nPourquoi on souhaite être excellents ?\nStop, ça y est, j'arrête de penser, j'vais marcher,\nStop, allez, j'arrête d'me presser,\nJ'arrête de penser, j'vais marcher, j'vais sourire,\nEt si on cherchait juste à vivre\nAu lieu de courir pour survivre ?\nLes chapitres s’effacent trop vite,\nEt laissent des traces qu’on évite.{/i}{/cps}{w=22.0}{nw}"
            
            hide radio_allumee_day_anim
            jump .bedroom_loop




        elif _return == "pc":
            call screen ch3_pc_password_screen
            
            if _return == "cancel_password":
                jump .bedroom_loop
                
            voice audio.a_voice_chap3_1
            v "Aïe, aïe, aïe, vous n’avez pas donné le mot magique.{w=2.8}{nw}"

            
            jump .bedroom_loop


        elif _return == "kitchen":
            jump .kitchen_room

    label .kitchen_room:
        scene bg kitchen_empty with dissolve
        $ renpy.music.set_volume(1.0, channel='music')
        play music soundtrack_empty_room loop volume 1.0
        
        show screen ch3_kitchen_screen
        $ _return = ui.interact()

        if _return == "father_call":
            stop sound
            $ ch3_phone_called = True
            
            show superphone_wallpaper zorder 100
            show father talk at father_in_phone zorder 101
            show superphone_frame zorder 102
            with dissolve

            voice "assets/voices/father/chapitre_3/father_chap3_1.ogg"
            father "Euh… Excuse-moi de te déranger, mais est-ce que tu peux passer à la supérette, s'il te plaît ? J'aurais besoin de te parler...{nw}"

            show father idle at father_in_phone zorder 101
            voice "assets/voices/player_male/chapitre_3/player_m_chap3_2.ogg"
            n "Oui, bien sûr… Je pars tout de suite.{nw}"

            show father talk at father_in_phone zorder 101
            voice "assets/voices/father/chapitre_3/father_chap3_2.ogg"
            father "Très bien, à tout à l’heure !{nw}"

            hide father
            hide superphone_frame
            hide superphone_wallpaper
            with dissolve

            jump .kitchen_room

        elif _return == "open_phone":
            call screen ch3_superphone_screen

            if _return == "map":
                stop music fadeout 0.5
                hide screen ch3_kitchen_screen
                jump ch3_scene_2
            elif _return == "time_travel":
                stop music fadeout 0.5
                hide screen ch3_kitchen_screen
                jump ch3_scene_timemachine
            elif _return == "inventory":
                call screen ch3_inventory_modal
                if _return == "read_journal_from_inv":
                    call screen ch3_newspaper_modal
                jump .kitchen_room
            else:
                jump .kitchen_room



        elif _return == "read_journal":
            call screen ch3_newspaper_modal
            $ ch3_journal_read = True
            $ ch3_journal_in_inventory = True
            
            show screen notify("Le journal a été ajouté à votre inventaire.")
            
            voice audio.a_voice_chap3_2
            v "Une belle photo de famille…{nw}"
            
            voice "assets/voices/player_male/chapitre_3/player_m_chap3_2b.ogg"
            n "Qu'est-ce que tu veux dire ?{nw}"
            
            voice audio.a_voice_chap3_2b
            v "…{nw}"
            
            voice "assets/voices/player_male/chapitre_3/player_m_chap3_2c.ogg"
            n "Pourquoi tu ne veux pas répondre à cette question ?{nw}"
            
            voice audio.a_voice_chap3_3
            v "Certaines réponses ne se dévoilent qu'à celles et ceux qui osent les chercher.{nw}"
            
            jump .kitchen_room

        elif _return == "back_to_bedroom":
            stop music fadeout 0.5
            hide screen ch3_kitchen_screen
            jump .bedroom_loop



# ----------------------------------------------------------------------
# SCÈNE 2 : CARTE DE LA VILLE (MINDVENTURE)
# ----------------------------------------------------------------------
label ch3_scene_2:
    hide screen ch3_kitchen_screen
    play music soundtrack_map loop
    
    call screen ch3_map_screen

    if _return == "go_home":
        stop music fadeout 0.5
        jump ch3_return_bedroom
    elif _return == "go_superette":
        stop music fadeout 0.5
        if ch3_visited_superette:
            jump ch3_scene_3_return
        else:
            jump ch3_scene_3
    elif _return == "go_training":
        stop music fadeout 0.5
        jump ch3_scene_4


label ch3_return_bedroom:
    hide screen ch3_kitchen_screen
    scene bg bedroom_daylight with fade
    show pc_chambre_day at pc_chambre_position zorder 1
    show radio_day at radio_position zorder 1
    $ renpy.music.set_volume(1.0, channel='music')
    play music soundtrack_empty_room loop volume 1.0
    jump ch3_scene_1.bedroom_loop



# ----------------------------------------------------------------------
# SCÈNE 3 : DEVANT LA SUPÉRETTE
# ----------------------------------------------------------------------
label ch3_scene_3:
    hide screen ch3_kitchen_screen
    scene bg superette_day with dissolve
    show screen superphone_icon
    play music soundtrack_urban_traffic loop

    show father talk at father_superette_pos zorder 101

    voice "assets/voices/father/chapitre_3/father_chap3_3.ogg"
    father "Tu vois cette supérette ?{nw}"

    show father idle at father_superette_pos zorder 101
    voice "assets/voices/player_male/chapitre_3/player_m_chap3_3.ogg"
    n "Bah oui, c’est la tienne, j'y ai passé la moitié de mon enfance.{nw}"

    show father talk at father_superette_pos zorder 101
    voice "assets/voices/father/chapitre_3/father_chap3_4.ogg"
    father "Justement… Je ne t’en ai jamais vraiment parlé, mais les affaires ne vont vraiment pas bien depuis quelque temps.{nw}"

    show father idle at father_superette_pos zorder 101
    voice "assets/voices/player_male/chapitre_3/player_m_chap3_4.ogg"
    n "Comment ça ?{nw}"

    show father talk at father_superette_pos zorder 101
    voice "assets/voices/father/chapitre_3/father_chap3_5.ogg"
    father "Les ventes baissent… Chaque mois, j’ai un peu plus de mal à joindre les deux bouts.{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_6.ogg"
    father "Et pour être totalement transparent avec toi, je me demande comment je vais payer le loyer… et surtout comment je vais pouvoir financer tes études et celles de ta sœur.{nw}"

    show father idle at father_superette_pos zorder 101
    voice "assets/voices/player_male/chapitre_3/player_m_chap3_5.ogg"
    n "Pourtant, il y a toujours du monde dans le magasin…{nw}"

    show father talk at father_superette_pos zorder 101
    voice "assets/voices/father/chapitre_3/father_chap3_7.ogg"
    father "Oui, mais beaucoup moins qu'avant, et avoir du passage ne veut pas forcément dire faire du chiffre d’affaires.{nw}"

    voice "assets/voices/father/chapitre_3/father_chap3_8.ogg"
    father "Certains clients achètent moins qu’avant, d’autres repartent les mains vides…{nw}"

    # Boucle de questions obligatoires
    $ ch3_superette_q1 = False
    $ ch3_superette_q2 = False

    label .father_questions_loop:
        show father idle at father_superette_pos zorder 101
        menu:
            "Tu as demandé ce que veulent les clients ?" if not ch3_superette_q1:
                $ ch3_superette_q1 = True
                voice "assets/voices/player_male/chapitre_3/player_m_chap3_6a.ogg"
                n "Tu as demandé ce que veulent les clients ?{nw}"
                
                show father talk at father_superette_pos zorder 101
                voice "assets/voices/father/chapitre_3/father_chap3_9a.ogg"
                father "Oui, certains me disent que tout va bien. D'autres me disent que les prix sont trop élevés. D'autres encore me disent qu’ils trouvent tout ce qu'ils cherchent, et d’autres non !{nw}"
                
                voice "assets/voices/father/chapitre_3/father_chap3_9b.ogg"
                father "Au final, je ne sais plus quoi penser. Parfois, je me demande si je ne passe pas à côté de quelque chose.{nw}"
                
                jump .father_questions_loop

            "Comment expliques-tu cette situation ?" if not ch3_superette_q2:
                $ ch3_superette_q2 = True
                voice "assets/voices/player_male/chapitre_3/player_m_chap3_6b.ogg"
                n "Comment expliques-tu cette situation ?{nw}"
                
                show father talk at father_superette_pos zorder 101
                voice "assets/voices/father/chapitre_3/father_chap3_10a.ogg"
                father "Les charges augmentent… La concurrence est plus forte, les grandes surfaces cassent les prix et les clients commandent sur Internet.{nw}"
                
                voice "assets/voices/father/chapitre_3/father_chap3_10b.ogg"
                father "Et moi, j'ai l'impression de courir dans tous les sens sans réussir à améliorer la situation…{nw}"
                
                jump .father_questions_loop

    show father idle at father_superette_pos zorder 101
    voice "assets/voices/player_male/chapitre_3/player_m_chap3_7.ogg"
    n "Et tu n’as aucun moyen de savoir ce que pensent réellement les clients ?{nw}"

    show father talk at father_superette_pos zorder 101
    voice "assets/voices/father/chapitre_3/father_chap3_11.ogg"
    father "Peut-être à partir des avis laissés par les clients sur Internet… mais il y en a trop. Franchement, je n’ai ni le temps ni l’énergie de tous les lire.{nw}"

    show father idle at father_superette_pos zorder 101
    voice "assets/voices/player_male/chapitre_3/player_m_chap3_8.ogg"
    n "Ça me fait penser qu’une amie m’a parlé d’une formation gratuite chez MindForma sur l’intelligence artificielle.{nw}"

    show father songeur talk at father_superette_pos zorder 101
    voice "assets/voices/father/chapitre_3/father_chap3_12.ogg"
    father "Une formation sur l’intelligence artificielle ? Alors que je n’arrive déjà pas à faire fonctionner une machine à café…{nw}"

    show father songeur idle at father_superette_pos zorder 101
    voice "assets/voices/player_male/chapitre_3/player_m_chap3_9.ogg"
    n "Justement, ce n’est pas toi qui suivrais la formation, mais moi !{nw}"

    show father songeur talk at father_superette_pos zorder 101
    voice "assets/voices/father/chapitre_3/father_chap3_13.ogg"
    father "Si tu penses que ça peut aider, vas-y. De toute façon, on n’a plus grand-chose à perdre...{nw}"


    $ ch3_visited_superette = True
    hide father with dissolve
    stop music fadeout 0.5

    # Le joueur retourne sur la carte pour aller au centre de formation
    jump ch3_scene_2


label ch3_scene_3_return:
    scene bg superette_day with dissolve
    show screen superphone_icon
    play music soundtrack_urban_traffic loop

    show father songeur talk at father_superette_pos zorder 101
    voice "assets/voices/father/chapitre_3/father_chap3_14.ogg"
    father "Tu es déjà de retour ?{nw}"

    show father songeur idle at father_superette_pos zorder 101
    menu:
        "J'ai trouvé une solution pour améliorer la situation...":
            voice "assets/voices/player_male/chapitre_3/player_m_chap3_10a.ogg"
            n "J'ai trouvé une solution pour améliorer la situation...{nw}"

            show father songeur talk at father_superette_pos zorder 101
            voice "assets/voices/father/chapitre_3/father_chap3_15a.ogg"
            father "Formidable ! Et moi, j'ai trouvé comment faire fonctionner la machine à café. Je veux bien croire aux miracles, mais là quand même...{nw}"

            $ add_experience(-5)


        "Je me suis trompé de direction. Je vais au centre de formation...":
            voice "assets/voices/player_male/chapitre_3/player_m_chap3_10b.ogg"
            n "Je me suis trompé de direction. Je vais au centre de formation...{nw}"

            show father songeur talk at father_superette_pos zorder 101
            voice "assets/voices/father/chapitre_3/father_chap3_15b.ogg"
            father "Bonne idée. Apprends tout ce que tu peux... et si tu trouves aussi comment faire fonctionner cette machine à café, je suis preneur.{nw}"

    hide father with dissolve
    stop music fadeout 0.5
    jump ch3_scene_2



# ----------------------------------------------------------------------
# SCÈNE 4 : AU CENTRE DE FORMATION MINDFORMA
# ----------------------------------------------------------------------
label ch3_scene_4:
    scene bg training_center with dissolve
    show screen superphone_icon
    play music soundtrack_classroom loop

    show trainer talk at trainer_pos with dissolve

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_1.ogg"
    trainer "Est-ce que vous connaissez le point commun entre une canne, une paire de lunettes et une intelligence artificielle ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_2.ogg"
    trainer "À première vue, absolument rien ! Et pourtant... derrière ces trois outils se cache la même idée.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_3.ogg"
    trainer "Regardez : une canne nous aide à avancer et des lunettes à mieux voir. Et l'intelligence artificielle, alors ? Eh bien, elle peut nous aider à analyser une quantité d'informations qu'on aurait bien du mal à traiter seuls.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_4.ogg"
    trainer "Et remarquez quelque chose : les lunettes n'ont jamais remplacé nos yeux. Alors pourquoi l'intelligence artificielle devrait-elle remplacer notre cerveau ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_5.ogg"
    trainer "Retenez bien cette idée : un bon outil ne nous remplace pas. Il nous aide à mieux faire ce que nous faisons déjà.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_6.ogg"
    trainer "Alors aujourd'hui, je ne vais pas vous faire un grand discours sur « l'IA qui va révolutionner le monde ». On va faire quelque chose de beaucoup plus intéressant, quelque chose de bien plus concret. On va partir d'un problème rencontré dans toutes les entreprises, et voir ce que l'IA peut réellement nous apporter.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_7.ogg"
    trainer "Prenons un sujet que toutes les entreprises pensent bien connaître : leurs clients. On sait ce qu'ils veulent, non ? Enfin... c'est ce qu'on croit.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_8.ogg"
    trainer "« Nos clients adorent notre accueil. » « Ils trouvent nos prix trop élevés. » « Ils veulent plus de choix. » Vous avez déjà entendu ce genre de phrases ? Peut-être même que vous les avez déjà prononcées !{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_9.ogg"
    trainer "Et peut-être que tout cela est vrai. Mais comment peut-on en être certain ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_10.ogg"
    trainer "Bien souvent, ces certitudes viennent de quelques expériences qui nous ont marqués émotionnellement. Un client particulièrement satisfait, une critique difficile à oublier... et nous voilà convaincus d'avoir compris ce que pensent tous les autres !{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_11.ogg"
    trainer "Notre intuition est précieuse. Mais elle peut aussi nous raconter de belles histoires... et parfois nous induire en erreur.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_12.ogg"
    trainer "Alors, on va la mettre à l'épreuve. Qu'est-ce que les clients disent réellement ? Qu'est-ce qui revient le plus souvent ? Et surtout... qu'est-ce qu'on peut en faire pour prendre de meilleures décisions ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_13.ogg"
    trainer "Alors, plutôt que de supposer ce que pensent les clients... pourquoi ne pas leur donner la parole ? C'est justement ce qu'on va faire, en analysant les avis qu'ils ont laissés sur Internet.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_14.ogg"
    trainer "Téléchargez tout d'abord le fichier Excel contenant les avis clients de la supérette puis ouvrez-le dans un tableur pour répondre aux questions.{nw}"

    # Lancement du Quiz Excel
    call ch3_excel_quiz_sequence


    voice "assets/voices/trainer/chapitre_3/trainer_chap3_15.ogg"
    trainer "Avec quelques calculs et quelques indicateurs, on a déjà une première vision de la situation. Mais les chiffres ne disent pas tout.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_16.ogg"
    trainer "Ils peuvent nous dire combien. Pas toujours pourquoi. Et pour comprendre ce que pensent réellement les clients... il faut aller voir ce qu'ils racontent dans leurs commentaires.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_17.ogg"
    trainer "Et là, les choses se compliquent un peu. Ton fichier ne contient qu'une centaine d'avis. Pourtant, les lire, les comprendre, les comparer... un par un... ça prend déjà du temps.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_18.ogg"
    trainer "Imaginez maintenant une entreprise qui reçoit plusieurs centaines, voire plusieurs milliers de retours clients chaque mois. Vous imaginez le temps qu'il faudrait pour analyser tout ça ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_19.ogg"
    trainer "Et pourtant, ces milliers de commentaires contiennent peut-être des informations essentielles. Des problèmes qui reviennent, des attentes qui émergent, des points forts qu'on n'avait même pas identifiés... Alors, qu'est-ce qu'on fait ? On renonce à les analyser ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_20.ogg"
    trainer "Eh bien, c'est précisément là que l'intelligence artificielle devient intéressante.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_21.ogg"
    trainer "Elle ne va pas décider à notre place. En revanche, elle peut faire en quelques instants ce qui nous demanderait des heures, voire des jours ou des semaines : parcourir tous ces commentaires, repérer les tendances et identifier les attentes qui reviennent le plus souvent.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_22.ogg"
    trainer "Mais attention... il y a un piège. L'intelligence artificielle peut analyser des milliers d'avis, oui. Mais encore faut-il lui expliquer lesquels prendre en compte...{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_23.ogg"
    trainer "Parce qu'après tout, est-ce qu'un commentaire vide, trop court ou vieux de plusieurs années doit compter autant qu'un avis récent et détaillé ? Pas forcément. C'est donc à nous de définir ce qui est pertinent... et ce qui ne l'est pas.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_24.ogg"
    trainer "Et pour ça, on va construire ensemble un arbre de décision. Étape par étape, c'est vous qui allez définir les règles qui permettront à l'intelligence artificielle d'identifier les avis à prendre en compte.{nw}"

    # Lancement de l'Arbre de Décision
    call ch3_decision_tree_sequence


    voice "assets/voices/trainer/chapitre_3/trainer_chap3_25.ogg"
    trainer "Très bien ! Notre arbre de décision est maintenant construit. L’IA peut suivre ces règles pour déterminer quels commentaires prendre en compte.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_26.ogg"
    trainer "Mais attention… il reste un problème. Regardez bien cet arbre de décision. Quelque chose pourrait empêcher l’IA de l’utiliser comme prévu. À vous de l’identifier.{nw}"

    call ch3_tree_problem_qcm_sequence

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_27.ogg"
    trainer "Exactement ! Vous connaissez la règle d’or ? Un algorithme doit être explicite. Et ici… une des règles manque justement de précision.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_28.ogg"
    trainer "Qu’est-ce qu’un avis « suffisamment détaillé » ? Deux mots ? Trois mots ? Une phrase entière ? À partir de quand considère-t-on qu’un commentaire l’est vraiment ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_29.ogg"
    trainer "Pour qu’un algorithme puisse appliquer cette règle de manière cohérente, il faut définir un critère mesurable. Alors, il faut trancher !{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_30.ogg"
    trainer "Pour cet exercice, on va considérer qu’un commentaire est suffisamment détaillé à partir de trois mots. Pourquoi trois ? Parce que ça nous permet de conserver des avis courts, mais tout à fait exploitables : « Beaucoup trop cher », par exemple, ou « Personnel très agréable ».{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_31.ogg"
    trainer "Est-ce que ce seuil est parfait ? Non. Mais il a deux avantages : il est clair et il est mesurable. Et surtout, il permet d’appliquer la même règle à tous les commentaires.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_32.ogg"
    trainer "Et c’est important : la qualité d’une analyse dépend des données qu’on choisit de prendre en compte.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_33.ogg"
    trainer "Maintenant que nos règles sont claires, voyons ce que l’intelligence artificielle est capable de faire avec tous ces commentaires.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_34.ogg"
    trainer "Mais avant ça… encore faut-il lui donner les bonnes instructions ! Alors, parmi ces prompts, lequel permettra à l’IA d’appliquer correctement l’arbre de décision que nous venons de construire ?{nw}"

    # Lancement de la sélection du Prompt
    call ch3_prompt_selection_sequence


    voice "assets/voices/trainer/chapitre_3/trainer_chap3_35.ogg"
    trainer "Téléchargez maintenant le document texte contenant le prompt. Copiez-collez ensuite son contenu dans une intelligence artificielle, n’oubliez pas d’ajouter le fichier Excel puis lancez l'analyse des avis clients.{nw}"

    # Lancement de l'Exercice 4 : Analyse quantitative avec l'IA
    call ch3_ex4_ai_analysis_sequence


    voice "assets/voices/trainer/chapitre_3/trainer_chap3_36.ogg"
    trainer "Comme vous pouvez le constater, les résultats sont différents de ceux obtenus lors de notre première analyse avec le tableur.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_37.ogg"
    trainer "Cette fois, l’intelligence artificielle s’est appuyée sur l’arbre de décision que nous avons construit pour ne retenir que les commentaires les plus exploitables.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_38.ogg"
    trainer "Et retenez bien une chose : la qualité d’une analyse dépend autant des données qu’on utilise que des instructions qu’on donne à l’IA. Des données pertinentes et des instructions précises… c’est la base pour obtenir des résultats fiables.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_39.ogg"
    trainer "Mais maintenant, une question beaucoup plus intéressante se pose : À partir de cette analyse, quelles actions recommanderiez-vous pour améliorer la supérette ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_40.ogg"
    trainer "Pour répondre, il nous manque encore une information : quelles sont les attentes qui reviennent le plus souvent ? Parmi les commentaires que nous venons d’analyser, nous avons identifié neuf attentes principales.{nw}"


    # Lancement de l'Exercice 5 : Analyse qualitative avec l'IA
    call ch3_ex5_qualitative_sequence


    voice "assets/voices/trainer/chapitre_3/trainer_chap3_41.ogg"
    trainer "Vous avez donné les mêmes avis et les mêmes consignes… à deux intelligences artificielles différentes. Et pourtant, vous l’avez vu : elles n’obtiennent pas exactement les mêmes résultats. Étonnant, non ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_42.ogg"
    trainer "Eh bien, pas vraiment. Compter des avis, c’est une chose. Comprendre ce qu’une personne a voulu exprimer dans un commentaire… c’en est une autre.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_43.ogg"
    trainer "Il faut interpréter le sens des mots, des phrases, parfois même leur contexte. C’est ce qu’on appelle l’analyse sémantique.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_44.ogg"
    trainer "Et attention : ce n’est pas propre à l’intelligence artificielle ! Donnez le même commentaire à deux personnes… elles ne l’interpréteront pas forcément de la même façon. Et elles pourraient très bien le classer dans deux catégories différentes.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_45.ogg"
    trainer "Autrement dit, dès qu’on cherche à comprendre le sens d’un commentaire, il reste toujours une part d’interprétation. Et c’est important de le garder en tête quand on analyse les résultats d’une IA.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_46.ogg"
    trainer "Alors, qu’est-ce qu’on sait à ce stade ? D’abord, que le principal point fort de la supérette, c’est la qualité de l’accueil assuré par le personnel. Et puis, nous avons identifié les principales attentes exprimées par les clients.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_47.ogg"
    trainer "C’est très bien. Mais maintenant… qu’est-ce qu’on fait de toutes ces informations ? Plusieurs pistes d’amélioration sont possibles… mais encore faut-il choisir lesquelles.{nw}"

    # Priorités (0 XP)
    call screen ch3_priority_ranking_screen


    voice "assets/voices/trainer/chapitre_3/trainer_chap3_48.ogg"
    trainer "Intéressant… Mais attendez une seconde ! Sur quoi repose toute cette analyse ? Uniquement sur les avis publiés sur Internet ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_49.ogg"
    trainer "Ces avis sont précieux, bien sûr. Mais sont-ils vraiment représentatifs de tous les clients ? Et ceux qui ne publient jamais d’avis, par exemple… qu’est-ce qu’on sait d’eux ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_50.ogg"
    trainer "Et ce n’est pas tout. On a identifié des axes d’amélioration. Très bien. Mais un axe d’amélioration… ce n’est pas encore une solution.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_51.ogg"
    trainer "Et les solutions possibles sont très nombreuses… certaines peuvent être mises en place rapidement, alors que d’autres demanderont plusieurs mois, voire plusieurs années.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_52.ogg"
    trainer "Prenons un exemple : « proposer des prix plus compétitifs ». Très bien. Mais concrètement, qu’est-ce qu’on fait ? On baisse les prix ? De combien ? On propose d’autres gammes de produits ? Lesquelles ? Et surtout… quelles seraient les conséquences sur les marges et, plus largement, sur le modèle économique de la supérette ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_53.ogg"
    trainer "Et même lorsqu’on aura identifié les projets à mettre en place, il restera encore une question essentielle : sont-ils réellement réalisables ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_54.ogg"
    trainer "Est-ce qu’on a le budget ? Les compétences ? Le temps ? Quels sont les risques ? Et surtout… est-ce que la direction de l’entreprise a réellement envie de les porter ?{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_55.ogg"
    trainer "Vous voyez où je veux en venir ? Une bonne décision ne repose jamais sur une seule information. Il faut croiser les regards, confronter les données… et vérifier qu’une solution est réellement faisable avant de se lancer.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_56.ogg"
    trainer "Pour aller plus loin, il va donc falloir chercher d’autres informations. À vous de découvrir lesquelles… et où les trouver.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_57.ogg"
    trainer "Ah, au fait… Avant de vous laisser partir… Vous connaissez le point commun entre les humains et les intelligences artificielles ?{nw}"

    show trainer talk at trainer_pos
    menu:
        "Euh... Pas vraiment.":
            voice "assets/voices/player/chapitre_3/player_m_chap3_11a.ogg"
            n "Euh... Pas vraiment.{nw}"
        "Ils buguent parfois ?":
            voice "assets/voices/player/chapitre_3/player_m_chap3_11b.ogg"
            n "Ils buguent parfois ?{nw}"

    show trainer talk at trainer_pos
    voice "assets/voices/trainer/chapitre_3/trainer_chap3_58.ogg"
    trainer "Ils oublient tous les deux… s'ils ne conservent pas leurs connaissances quelque part.{nw}"

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_59.ogg"
    trainer "Dites-moi… vous avez pris des notes ?{nw}"

    show trainer talk at trainer_pos
    menu:
        "Pas besoin de notes, je m'en souviendrai.":
            voice "assets/voices/player/chapitre_3/player_m_chap3_12a.ogg"
            n "Pas besoin de notes, je m'en souviendrai.{nw}"
        "Prendre des notes ? Il y a l'IA pour ça !":
            voice "assets/voices/player/chapitre_3/player_m_chap3_12b.ogg"
            n "Prendre des notes ? Il y a l'IA pour ça !{nw}"

    show trainer cool at trainer_pos
    voice "assets/voices/trainer/chapitre_3/trainer_chap3_60.ogg"
    trainer "Je m'en doutais... Heureusement que j'avais anticipé !{nw}"

    # Déblocage Application Codex pendant la réplique
    $ ch3_codex_unlocked = True
    play sound "assets/soundtracks/sound_effects/sound-phone.mp3" volume 1.0
    show expression Transform("assets/Chapitre 02/superphone_regular-wallpaper.webp", xysize=(380, 800)) as phone_bg at superphone_grow zorder 100
    show expression Transform("assets/ui/app_codex.png", xysize=(150, 150)) as phone_app_codex at superphone_grow zorder 101
    show screen notify("Tu obtiens l'application Codex pour ton superphone !")

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_61.ogg"
    trainer "Je vous présente le Codex ! Une nouvelle application de votre Superphone. Elle conservera automatiquement les notions essentielles que vous découvrirez au cours de votre aventure. Et si vous voulez aller plus loin, vous y trouverez aussi des contenus complémentaires.{nw}"

    hide phone_bg
    hide phone_app_codex

    voice "assets/voices/trainer/chapitre_3/trainer_chap3_62.ogg"
    trainer "Voilà, ce sera tout pour aujourd’hui. Continuez votre enquête… et revenez me voir quand vous serez prêt à approfondir votre analyse.{nw}"


    hide trainer with dissolve
    stop music fadeout 1.0

    scene black with dissolve
    call screen ch3_demo_end_screen
    return



# ==========================================================
# SCÈNE MACHINE À VOYAGER DANS LE TEMPS (DEPUIS LE SUPERPHONE)
# ==========================================================
label ch3_scene_timemachine:
    stop music fadeout 0.5
    stop sound
    scene timemachine_loop_anim with dissolve
    play sound "assets/soundtracks/sound_effects/sound_timemachine_1.ogg" volume 0.8 loop

    
    label .timemachine_loop:
        call screen ch3_timemachine_screen
        
        if _return == "teleport_bagdad":
            stop sound
            jump ch2_scene_bagdad
        elif _return == "teleport_london":
            stop sound
            jump ch2_scene_ada
        elif _return == "demo_notice":
            show screen notify("Indisponible dans la version démo")
            jump .timemachine_loop
        elif _return == "open_phone":
            call screen ch3_superphone_screen
            if _return == "map":
                stop sound
                jump ch3_scene_2
            elif _return == "time_travel":
                jump .timemachine_loop
            else:
                jump .timemachine_loop
        elif _return == "leave_timemachine":
            stop sound
            jump ch3_return_bedroom



# ==========================================================
# GESTION DU QUIZ EXCEL ET DES TENTATIVES / AUDIO
# ==========================================================
label ch3_excel_quiz_sequence:
    $ ch3_excel_tries = 0
    $ ch3_excel_q1_ans = ""
    $ ch3_excel_q2_ans = ""
    $ ch3_excel_q3_ans = ""
    $ ch3_excel_q4_ans = ""
    $ ch3_excel_q5_ans = ""
    $ ch3_excel_q6_ans = ""

    label .quiz_loop:
        $ ch3_excel_tries += 1
        call screen ch3_excel_quiz_1_screen
        
        $ q1_ok = ch3_excel_q1_ans.strip() == "102"
        $ q2_ok = ch3_excel_q2_ans.strip() == "57"
        $ q3_ok = ch3_excel_q3_ans.strip() in ["27", "26"]
        $ q4_ok = ch3_excel_q4_ans.strip() in ["05/07/2026", "5/7/2026"]
        $ q5_ok = ch3_excel_q5_ans.strip() in ["12/04/2016", "12/4/2016"]
        $ q6_ok = ch3_excel_q6_ans.strip().replace(',', '.') in ["3.45", "3,45"]
        
        $ all_ok = q1_ok and q2_ok and q3_ok and q4_ok and q5_ok and q6_ok
        
        if all_ok:
            if ch3_excel_tries == 1:
                $ add_experience(15)
                show screen notify("Vous avez gagné 15 points d'expérience !")
            else:
                $ add_experience(10)
                show screen notify("Vous avez gagné 10 points d'expérience !")
            return
        else:
            show trainer talk at trainer_pos
            if ch3_excel_tries == 1:
                voice audio.a_voice_chap3_4
                v "Hum hum, alors comme ça on ne maîtrise pas encore les technologies de pointe comme Excel ?{nw}"
                jump .quiz_loop
            else:
                voice audio.a_voice_chap3_5
                v "Excel, c'est plus fort que toi !{nw}"
                
                # Affichage des bonnes réponses UNIQUEMENT après la phrase "Excel, c'est plus fort que toi !"
                call screen ch3_excel_results_modal
                return

# ==========================================================
# GESTION DE L'ARBRE DE DÉCISION ET DES TENTATIVES / AUDIO
# ==========================================================
label ch3_decision_tree_sequence:
    $ ch3_tree_tries = 0
    $ reset_tree_slots()

    label .tree_loop:
        $ ch3_tree_tries += 1

    label .tree_interact:
        call screen ch3_decision_tree_screen
        
        if _return == "reset":
            $ reset_tree_slots()
            jump .tree_interact
        
        $ is_correct = (tree_slot_1 == "rule_1") and (tree_slot_2 == "rule_2") and (tree_slot_3 == "rule_3")
        
        if is_correct:
            if ch3_tree_tries == 1:
                $ add_experience(15)
                show screen notify("Vous avez gagné 15 points d'expérience !")
            else:
                $ add_experience(10)
                show screen notify("Vous avez gagné 10 points d'expérience !")
            return
        else:
            show trainer talk at trainer_pos
            if ch3_tree_tries == 1:
                voice audio.a_voice_chap3_6
                v "Une intelligence artificielle ne devine pas. Elle suit les règles que tu lui donnes. Essaie de nouveau.{nw}"
                $ reset_tree_slots()
                jump .tree_loop
            else:
                voice audio.a_voice_chap3_7
                v "Non, toujours pas.{nw}"
                
                # Présenter la bonne réponse
                $ tree_slot_1 = "rule_1"
                $ tree_slot_2 = "rule_2"
                $ tree_slot_3 = "rule_3"
                call screen ch3_decision_tree_screen(show_solution=True)
                return

# ==========================================================
# GESTION DU QCM PROBLÈME ARBRE DE DÉCISION
# ==========================================================
label ch3_tree_problem_qcm_sequence:
    $ ch3_tree_qcm_tries = 0
    
    label .qcm_loop:
        $ ch3_tree_qcm_tries += 1
        call screen ch3_tree_problem_qcm_screen
        
        if _return == "D":
            if ch3_tree_qcm_tries == 1:
                $ add_experience(15)
                show screen notify("Vous avez gagné 15 points d'expérience !")
            elif ch3_tree_qcm_tries == 2:
                $ add_experience(10)
                show screen notify("Vous avez gagné 10 points d'expérience !")
            else:
                $ add_experience(5)
                show screen notify("Vous avez gagné 5 points d'expérience !")
            
            voice audio.trainer_chap3_25d
            trainer "Exactement ! Par exemple, qu'est-ce qu'un avis « suffisamment détaillé » ? Deux mots ? Trois mots ? Une phrase entière ? Comment fixer la limite ? Pour qu'un algorithme puisse appliquer cette règle de manière cohérente, il faut définir un critère mesurable.{nw}"
            
            voice audio.trainer_chap3_25e
            trainer "Dans cet exercice, nous considérerons qu'un commentaire est suffisamment détaillé s'il contient au moins trois mots. Pourquoi ce seuil ? Parce qu'il permet de conserver des commentaires courts, mais exploitables, comme « Beaucoup trop cher » ou « Personnel très agréable ».{nw}"
            
            voice audio.trainer_chap3_25f
            trainer "Ce critère n'est pas parfait, mais il est précis et mesurable. Il peut donc être appliqué de la même manière à tous les commentaires.{nw}"
            return
            
        elif _return == "A":
            show trainer talk at trainer_pos
            voice audio.a_voice_chap3_10
            v "Mauvaise réponse. Le nombre d'étapes n'est pas le problème. Observe plutôt la façon dont certaines règles sont formulées.{nw}"
            jump .qcm_loop
            
        elif _return == "B":
            show trainer talk at trainer_pos
            voice audio.a_voice_chap3_12
            v "Mauvaise réponse. Une IA peut tout à fait appliquer les règles d'un arbre de décision, à condition qu'elles soient suffisamment précises. Cherche plutôt une règle qui pourrait être interprétée de différentes façons.{nw}"
            jump .qcm_loop
            
        elif _return == "C":
            show trainer talk at trainer_pos
            voice audio.a_voice_chap3_11
            v "Mauvaise réponse. Un avis ancien peut toujours contenir des informations utiles. Il peut être moins prioritaire sans être ignoré. Cherche plutôt une règle qui pourrait être interprétée de différentes façons.{nw}"
            jump .qcm_loop

# ==========================================================
# GESTION DE LA SÉLECTION DU PROMPT ET DES TENTATIVES / AUDIO
# ==========================================================
label ch3_prompt_selection_sequence:
    $ ch3_prompt_tries = 0

    label .prompt_loop:
        $ ch3_prompt_tries += 1
        $ ch3_selected_prompt = None
        call screen ch3_prompt_selection_screen

        
        if _return == "prompt_C":
            if ch3_prompt_tries == 1:
                $ add_experience(15)
                show screen notify("Vous avez gagné 15 points d'expérience !")
            else:
                $ add_experience(10)
                show screen notify("Vous avez gagné 10 points d'expérience !")
            return
        else:
            show trainer talk at trainer_pos
            voice audio.a_voice_chap3_8
            v "Mauvaise réponse.{nw}"
            jump .prompt_loop

# ==========================================================
# GESTION DE L'EXERCICE 4 ET DES TENTATIVES / AUDIO
# ==========================================================
label ch3_ex4_ai_analysis_sequence:
    $ ch3_ex4_tries = 0
    $ ch3_ex4_q1_ans = ""
    $ ch3_ex4_q2a_ans = ""
    $ ch3_ex4_q2b_ans = ""
    $ ch3_ex4_q2c_ans = ""
    $ ch3_ex4_q3_ans = ""

    label .ex4_loop:
        $ ch3_ex4_tries += 1
        call screen ch3_ex4_ai_analysis_screen
        
        $ q1_ok = ch3_ex4_q1_ans.strip() == "71"
        $ q2a_ok = ch3_ex4_q2a_ans.strip() == "38"
        $ q2b_ok = ch3_ex4_q2b_ans.strip() == "14"
        $ q2c_ok = ch3_ex4_q2c_ans.strip() == "19"
        $ q3_ok = ch3_ex4_q3_ans.strip().replace(',', '.') in ["3.39", "3,39"]
        
        $ all_ok = q1_ok and q2a_ok and q2b_ok and q2c_ok and q3_ok
        
        if all_ok:
            if ch3_ex4_tries == 1:
                $ add_experience(15)
                show screen notify("Vous avez gagné 15 points d'expérience !")
            else:
                $ add_experience(10)
                show screen notify("Vous avez gagné 10 points d'expérience !")
            return
        else:
            show trainer talk at trainer_pos
            if ch3_ex4_tries == 1:
                voice audio.a_voice_chap3_9
                v "Les données saisies sont incorrectes. Merci de recommencer.{nw}"
                jump .ex4_loop
            else:
                voice audio.a_voice_chap3_7
                v "Non, toujours pas.{nw}"
                
                # Présenter les bonnes réponses
                call screen ch3_ex4_results_modal
                return

# ==========================================================
# GESTION DE L'EXERCICE 5 ET DES TENTATIVES / AUDIO
# ==========================================================
label ch3_ex5_qualitative_sequence:
    call screen ch3_ex5_qualitative_screen
    
    $ add_experience(15)
    show screen notify("Vous avez gagné 15 points d'expérience !")
    
    # Explication post-exercice
    voice "assets/voices/trainer_chap3_35.ogg"
    trainer "Tu as utilisé deux intelligences artificielles pour analyser les mêmes avis avec les mêmes consignes. Pourtant, leurs résultats peuvent être légèrement différents.{nw}"

    voice "assets/voices/trainer_chap3_35a1.ogg"
    trainer "Contrairement à un simple calcul, l'analyse de commentaires nécessite d'interpréter le sens des mots et des phrases : c'est ce qu'on appelle l'analyse sémantique.{nw}"

    voice "assets/voices/trainer_chap3_35a2.ogg"
    trainer "Mais ce phénomène n'est pas propre aux IA ! Deux personnes peuvent elles aussi interpréter et classer différemment un même commentaire.{nw}"

    voice "assets/voices/trainer_chap3_35a3.ogg"
    trainer "L'analyse sémantique comporte donc toujours une part d'interprétation.{nw}"

    voice "assets/voices/trainer_chap3_35a4.ogg"
    trainer "Bref, nous savons désormais que le principal point fort du magasin est la qualité de l'accueil assuré par le personnel. Nous avons également identifié les principales attentes exprimées par les clients.{nw}"

    voice "assets/voices/trainer_chap3_35a5.ogg"
    trainer "À partir de là, plusieurs actions d'amélioration sont possibles.{nw}"
    return





