"""
    Fichier principal de la branche d'Alper pour l'application mobile Motus.
"""
from typing import Any
from pathlib import Path
from random import choice
from time import sleep
from kivy.core.window import Window
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.base import runTouchApp, stopTouchApp
from kivy.uix.popup import Popup

CHEMIN_IMAGES: str = '.\\button_image\\'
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
        )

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
        self.liste_de_mots: list[str] = (Path(__file__).parent / 'mots.txt').read_text(encoding='utf-8').split('\n')
        self.mot: str = choice(self.liste_de_mots)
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
            background_normal = f'{CHEMIN_IMAGES}{nom}_light.png',
            background_down = f'{CHEMIN_IMAGES}{nom}_dark.png',
            **kwargs,
        )
        bouton.bind(on_press = action)
        return bouton

    def ajouter_lettre(self, lettre: str) -> None:
        """
            Ajoute une lettre.
        """
        if self.ligne < NOMBRE_ESSAIS and self.colonne < NOMBRE_LETTRES:
            print(lettre)
            self.grille[self.ligne][self.colonne].text = lettre.upper()
            self.colonne += 1

    def effacer_lettre(self, *_) -> None:
        """
            Efface une lettre.
        """
        if self.colonne > 0:
            self.colonne -= 1
            self.grille[self.ligne][self.colonne].text = ''

    def valider(self, *_) -> None:
        """
            Valide un mot.
        """
        if self.colonne == NOMBRE_LETTRES:
            mot: str = ''
            for indice in range(NOMBRE_LETTRES):
                mot += self.grille[self.ligne][indice].text.lower()
            # Vérification si le mot écrit est le mot du jour.
            ...
            # ^^
            if mot in self.liste_de_mots:
                self.ligne += 1
                self.colonne = 0
                if self.ligne == NOMBRE_ESSAIS:
                    self.fin(False)
        else:
            print("appel1")
            self.animation_refus_mot()
            print("appel2")

    def recommencer(self) -> None:
        """
            Recommence une partie en enlevant tout les lettres insérés.
        """
        for mot in range(NOMBRE_ESSAIS):
            for lettre in range(NOMBRE_LETTRES):
                self.grille[mot][lettre].text = ''
        self.ligne = 0
        self.colonne = 0

    def animation_refus_mot(self):
        for colone in range(NOMBRE_LETTRES):
            self.grille[self.ligne][colone].background_color = [255,1,1,2]
        print("colo rouge")
        sleep(5)
        for colone in range(NOMBRE_LETTRES):
            self.grille[self.ligne][colone].background_color = [1,1,1,1]
        print("colo normal")
    

    def colorie_lettre(self, liste: list[Any]) -> None:
        """
            Colorie les cases des lettres en fonction de si les lettres sont vrais.
        """
        self.colonne = 0
        for reponse in liste:
            if reponse == 0:
                self.grille[self.ligne][self.colonne].background_color = [1,1,1,2]
            if reponse == 1:
                self.grille[self.ligne][self.colonne].background_color = [255,255,0,1]
            if reponse == 2:
                self.grille[self.ligne][self.colonne].background_color = [0,255,0,1]
            self.colonne += 1

    def quite(self, *args: Any) -> None:
        """
            Quitte l'application proprement.
        """
        stopTouchApp()

    def fin(self, type_de_fin: bool) -> None:
        """
            Affiche un popup en cas de fin de partie.
        """
        popup_layout: BoxLayout = BoxLayout(orientation = 'vertical')
        if type_de_fin:
            resultat_label = Label(text= 'Tu as réussi !!!\n Reviens demain pour un nouveau mot')
        else:
            resultat_label = Label(text= 'Tu as perdu T_T !\n Reviens demain pour un nouveau mot')
        quit_button: Button = Button(text = 'QUITTER l\'APPLICATION')
        popup_layout.add_widget(resultat_label)
        popup_layout.add_widget(quit_button)
        popup: Popup = Popup(title = 'FIN', content = popup_layout, size = (200, 200))
        popup.open()
        quit_button.bind(on_press = self.quite)

if __name__ == '__main__':
    runTouchApp(Motus())
