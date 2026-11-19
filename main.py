"""
    Fichier principal de la branche d'Alper pour l'application mobile Motus.
"""
from kivy.core.window import Window
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.base import runTouchApp
from kivy.graphics import Color, Rectangle

THEME: str = 'dark'
LETTRES: str = 'azertyuiopqsdfghjklmwxcvbn'

def main() -> BoxLayout:
    """
        Créer la fenêtre de l'écran pour le jeu.

        Entrée : Aucune.

        Sortie : Aucune.
    """
    Window.size = (350, 700)
    ecran: BoxLayout = BoxLayout(orientation = 'vertical')
    ecran.add_widget(Label(text = 'Motus'))
    for horizontale in range(6):
        ligne: BoxLayout = BoxLayout(orientation = 'horizontal')
        for verticale in range(5):
            texte: Label = Label(
                text = 'A',
                font_size = 100,
                pos = (horizontale*70, verticale*150)
            )
            with texte.canvas:
                Color(0, 1, 0, 0.25)
                Rectangle(pos = texte.pos, size = texte.size)
            ligne.add_widget(texte)
        ecran.add_widget(ligne)
    clavier: BoxLayout = BoxLayout(orientation = 'vertical')
    indice: int = 0
    for _ in range(2):
        ligne: BoxLayout = BoxLayout(orientation = 'horizontal')
        for _ in range(10):
            ligne.add_widget(Button(text = LETTRES[indice], background_color = [0, 192, 192, 0.6]))
            indice += 1
        clavier.add_widget(ligne)
    ligne: BoxLayout = BoxLayout(orientation = 'horizontal')
    ligne.add_widget(Button(text = '<-', size_hint_x = 2))
    for _ in range(6):
        ligne.add_widget(Button(text = LETTRES[indice], background_color = [0, 192, 192, 0.6]))
        indice += 1
    ligne.add_widget(Button(text = 'Valider', size_hint_x = 2))
    clavier.add_widget(ligne)
    ecran.add_widget(clavier)
    return ecran

if __name__ == "__main__":
    runTouchApp(main())
