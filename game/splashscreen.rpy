## Ce label remplace le menu principal et lance directement le jeu
## Pour réactiver le menu classique, renommez ce label en autre chose (ex: splashscreen_disabled)

label splashscreen:
    # Afficher le logo et le texte sur fond noir
    scene black
    
    show expression "assets/ui/logo_v2.webp" at truecenter:
        zoom 0.3
    
    show text "{size=35}Cliquez deux fois sur l'écran pour démarrer{/size}" at truecenter:
        yalign 0.85
        
    with Dissolve(1.5)
    
    # Attendre que le joueur clique ou appuie sur Entrée
    pause
    
    # Transition en fondu vers le noir avant l'affichage du menu principal
    scene black with Dissolve(1.0)
    
    return
