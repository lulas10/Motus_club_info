"""
    Fichier principal pour l'application mobile Motus.
"""
from typing import Any
from pathlib import Path
from random import choice
from kivy.app import App
from kivy.core.window import Window
from kivy.utils import platform
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup

CHEMIN_IMAGES: Path = Path(__file__).parent / 'button_image' # images pour les lettres du clavier
NOMBRE_ESSAIS: int = 6
NOMBRE_LETTRES: int = 5

class Case(Button):
    """
        Est une case dans la grille des tentatives.
    """
    def __init__(self, **kwargs: Any) -> None:
        """
            Constructeur de la classe Case.
        """
        super().__init__(
            disabled = True,
            disabled_color = (1,1,1,1),
            font_size = '32sp',
            **kwargs,
        ) # Ne pas chercher à comprendre ce que ça fait.

class Motus(BoxLayout):
    """
        L'écran principal du jeu.
    """
    def __init__(self, **kwargs: Any) -> None:
        """
            Constructeur de la classe Motus.
        """
        super().__init__(orientation='vertical', **kwargs)
        self.ligne: int = 0
        self.colonne: int = 0
        self.grille: list[Case] = []
        self.liste_de_mots: list[str] = (Path(__file__).parent / 'mots.txt').read_text(encoding='utf-8').splitlines()
        self.mot: str = choice(self.liste_de_mots) # On choisi le mot du jour de façon aléatoire.
        print(self.mot)
        if platform != 'android':               # Sur téléphone, l'app occupe tout l'écran
            Window.size = (300, 600)
        self.add_widget(Label(text = 'Motus'))
        for _ in range(NOMBRE_ESSAIS):
            ligne: BoxLayout = BoxLayout(orientation = 'horizontal')
            cases: list[Case] = [Case() for _ in range(NOMBRE_LETTRES)]
            for case in cases:
                ligne.add_widget(case)
            self.grille.append(cases)
            self.add_widget(ligne)
        clavier: BoxLayout = BoxLayout(orientation = 'vertical', size_hint_y = 1.4)
        chaine_lettre_bouton: list[str] = ['azertyuiop','qsdfghjklm','wxcvbn']
        for indice, lettres in enumerate(chaine_lettre_bouton):
            ligne = BoxLayout(orientation = 'horizontal')
            if indice == 2:
                ligne.add_widget(self.bouton_image('backspace', self.effacer_lettre, size_hint_x = 2))
            for lettre in lettres:
                ligne.add_widget(self.bouton_image(lettre, lambda _, l = lettre: self.ajouter_lettre(l)))
            if indice == 2:
                ligne.add_widget(self.bouton_image('valider', self.valider, size_hint_x = 2))
            clavier.add_widget(ligne)
        self.add_widget(clavier)

    def bouton_image(self, nom: str, action: str, **kwargs: Any) -> Button:
        """
            Ajoute l'image dédié à la lettre du clavier.
        """
        bouton: Button = Button(
            background_normal = str(CHEMIN_IMAGES / f'{nom}_light.png'),
            background_down = str(CHEMIN_IMAGES / f'{nom}_dark.png'),
            **kwargs,
        )
        bouton.bind(on_press = action)
        return bouton

    def ajouter_lettre(self, lettre: str) -> None:
        """
            Ajoute une lettre.
        """
        if self.ligne < NOMBRE_ESSAIS and self.colonne < NOMBRE_LETTRES:
            self.grille[self.ligne][self.colonne].text = lettre.upper()
            self.colonne += 1

    def effacer_lettre(self, *_) -> None:
        """
            Efface une lettre.
        """
        if self.colonne > 0:
            self.colonne -= 1
            self.grille[self.ligne][self.colonne].text = ''

    def valider(self, *_) -> None:              # PLACER LA VERIFICATION QUELQUE PART DANS CETTE FONCTION!
        """
            Valide un mot.

            Objectif : Vérifier si le mot écrit est le mot du jour pour apeller fin() et colorier les cases en utilisant colorie_lettre()
        """
        if self.colonne == NOMBRE_LETTRES:      # On ne veut pas valider un mot qui n'est pas 5 lettres.
            mot: str = ''
            for indice in range(NOMBRE_LETTRES):
                mot += self.grille[self.ligne][indice].text.lower() # On récupère le mot écrit du joueur
            if mot in self.liste_de_mots:       # Si le mot appartient au dictionnaire...
                liste_lettre_correct = []
                for i in range(NOMBRE_LETTRES):
                    if mot[i] == self.mot[i]:
                        liste_lettre_correct.append(2)
                    elif mot[i] in self.mot:
                        liste_lettre_correct.append(1)
                    else:
                        liste_lettre_correct.append(0)
                self.colorie_lettre(liste_lettre_correct)
                if liste_lettre_correct == [2,2,2,2,2]:
                    self.fin(True)
                self.ligne += 1                 # On passe à la ligne suivante
                self.colonne = 0                # On repart de la colonne 0
                if self.ligne == NOMBRE_ESSAIS: # Si on a épuisé toutes nos vies
                    self.fin(False)             # Fin de partie, ou False désigne la défaite

    def recommencer(self) -> None:
        """
            Recommence une partie en enlevant tout les lettres insérés. Fonction inutile.
        """
        for mot in range(NOMBRE_ESSAIS):
            for lettre in range(NOMBRE_LETTRES):
                self.grille[mot][lettre].text = ''
        self.ligne = 0
        self.colonne = 0

    def colorie_lettre(self, liste: list[Any]) -> None:
        """
            Colorie les cases des lettres en fonction de si les lettres sont vrais.
            0 : La lettre devient grise (lettre inexistant)
            1 : La lettre devient jaune (lettre au mauvaise endroit)
            2 : La lettre devient verte (lettre au bon endroit)
        """
        self.colonne = 0
        for reponse in liste:
            if reponse == 0:
                self.grille[self.ligne][self.colonne].background_color = [0.5,0.5,0.5,1]      # Colorie la lettre en grise
            if reponse == 1:
                self.grille[self.ligne][self.colonne].background_color = [1,1,0,1]  # Colorie la lettre en jaune
            if reponse == 2:
                self.grille[self.ligne][self.colonne].background_color = [0,1,0,1]    # Colorie la lettre en verte
            self.colonne += 1

    def quite(self, *_: Any) -> None:
        """
            Quitte l'application proprement.
        """
        App.get_running_app().stop()

    def fin(self, type_de_fin: bool) -> None:
        """
            Affiche un popup en cas de fin de partie.
            True désigne une victoire
            False désigne une défaite
        """
        popup_layout: BoxLayout = BoxLayout(orientation = 'vertical')
        if type_de_fin:
            resultat_label = Label(text= 'Tu as réussi !!!\n Reviens demain pour un nouveau mot')
        else:
            resultat_label = Label(text= 'Tu as perdu T_T !\n Reviens demain pour un nouveau mot')
        quit_button: Button = Button(text = 'QUITTER l\'APPLICATION')
        popup_layout.add_widget(resultat_label)
        popup_layout.add_widget(quit_button)
        popup: Popup = Popup(title = 'FIN', content = popup_layout, size_hint = (0.8, 0.4), auto_dismiss = False)
        popup.open()
        quit_button.bind(on_press = self.quite)

class MotusApp(App):
    def build(self) -> Motus:
        return Motus()

if __name__ == '__main__':
    MotusApp().run()
