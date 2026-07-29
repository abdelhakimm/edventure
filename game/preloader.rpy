## Écran de préchargement pour la version web
## Ce fichier précharge les assets critiques avant le démarrage du jeu

init -1 python:
    # Liste des assets à précharger
    preload_assets = [
        "assets/videos/menu_mindventure_light.webm",
        "assets/soundtracks/soundtrack_menu.ogg"
    ]
    
    # Variable pour suivre la progression
    preload_progress = 0.0

# Écran de chargement avec barre de progression
screen preloader_screen():
    zorder 100
    
    # Fond semi-transparent pour laisser voir la vidéo
    
    
    # Conteneur centré
    frame:
        xalign 0.5
        yalign 0.5
        xsize 600
        ysize 300
        background None

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 30
            
            # Le titre a été retiré
            
            # Texte de chargement
            text "Chargement...":
                size 30
                color "#cccccc"
                xalign 0.5
            
            # Barre de progression
            frame:
                xalign 0.5
                xsize 500
                ysize 40
                background "#333333"
                
                # Barre de progression remplie
                bar:
                    value AnimatedValue(preload_progress, 1.0, 0.5)
                    range 1.0
                    xsize 500
                    ysize 40
                    left_bar "#4CAF50"
                    right_bar "#555555"
            
            # Pourcentage
            text "[preload_progress:.0%]":
                size 25
                color "#ffffff"
                xalign 0.5

label exec_preloader:
    # Ce label est désormais appelé manuellement après la saisie du nom 
    # pour profiter du déblocage de l'autoplay Web après le premier clic.
    
    # Afficher l'écran de chargement
    show screen preloader_screen
    
    python:
        
        # Précharger les assets
        for i, asset in enumerate(preload_assets):
            # Mettre à jour la progression
            preload_progress = (i + 0.5) / len(preload_assets)
            renpy.pause(0.1, hard=True)
            
            # Précharger l'asset
            if asset.endswith(('.webp', '.webp', '.webp', '.webp')):
                # Précharger les images
                renpy.start_predict(asset)
                # Forcer le chargement en créant un displayable
                try:
                    renpy.displayable(asset)
                except:
                    pass
            elif asset.endswith(('.ogg', '.mp3', '.wav')):
                # Pour l'audio, on vérifie juste que le fichier est accessible
                # Le navigateur le mettra en cache lors du premier accès
                try:
                    renpy.loadable(asset)
                except:
                    pass
            
            # Mettre à jour la progression à 100% pour cet asset
            preload_progress = (i + 1.0) / len(preload_assets)
            renpy.pause(0.1, hard=True)
        
        # Attendre un peu pour que tout soit bien chargé
        renpy.pause(0.5, hard=True)
        
        # Progression complète
        preload_progress = 1.0
        renpy.pause(0.3, hard=True)
    
    # Cacher l'écran de chargement
    hide screen preloader_screen
    
    # Continuer vers le splashscreen ou le menu
    return
