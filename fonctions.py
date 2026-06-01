"""Ce fichier contient les fonctions nécessaires au jeu de pendu. Les fonctions ici peuvent être celles de l'inscription, de
 connexion, de création du fichier score, ..."""

from pathlib import Path
from donnees import *
import pickle
from random import choice

def recupererScore()->dict[str, int]:
	"""La fonction récupère les scores enregistrés si le fichier existe. On retourne un dcitionnaire: soit l'objet dépicklé, soit
	un dictionnaire vide. On se base sur cheminFichierScore défini dans donnees.py"""

	chemin = Path(FichierScore)
	if chemin.exists():		# Si le fichier existe, on le récupère
		with chemin.open("rb") as fichier_scores:
			scores = pickle.load(fichier_scores)
	else:	# Si le fichier n'existe pas...
		scores = {}
	return scores

def enregistrerScore(scores: dict[str, int]):
	"""La fonction va enregistrer les scores dans le fichier chemin. Elle prend en paramètre un dictionnaire des scores à 
	enregistrer."""
	cheminScore = Path(FichierScore)
	with cheminScore.open("wb") as fichier_scores:	# On écrase les aniens scores...
		pickle.dump(scores, fichier_scores)

def recupererNomUtilisateur() -> str:
	"""Fonction chargée de récupérer le nom de l'utilisateur. Le nom doit comporter au moins 4 caractères, dont des lettres 
	et des chiffers. Si le nom n'est pas cohérent, on appelle récursivement la fonction."""
	nomUtilisateur = input("Votre nom: \t")
	nomUtilisateur = nomUtilisateur.strip().capitalize()	# On met la première lettre en majuscule...
	if not nomUtilisateur.isalnum() or len(nomUtilisateur) < 4:
		print("Nom invalide.")
		return recupererNomUtilisateur()
	else:
		return nomUtilisateur

def recupererLettre() -> str:
	"""Cette fonction récupère une lettre saisie par l'utilisateur. Si la chaîne récupérrée n'est pas une lettre, on appelle
	récursivement la fonction jusqu'à obtenir une lettre."""

	lettre = input("Entre une lettre: \t")
	lettre = lettre.lower()
	if len(lettre)>1 or not lettre.isalpha():
		print("Vous n'avez pas saisi une lettre valide.")
		return recupererLettre()
	else:
		return lettre

def choisirMot() -> str:
	"""Cette fonction renvoie le mot choisi dans la liste des mots ListeMots. On va utiliser choice() pour choisir un mot au hasard."""
	return choice(ListeMots)

def recupererMotMasque(motComplet:str, lettresTrouvees: set[str]) -> str:
	"""Cette fonction renvoie le mot masqué, tout ou en partie en fonction :

	- Du mot d'origine (type str)
	- Des lettres déjà trouvées (type list)
	On renvoie le mot d'origine avec des * remplaçant les lettres que l'on n'a pas encore trouvées."""
	motMasque = ""
	for lettre in motComplet:
		if lettre in lettresTrouvees:
			motMasque += lettre
		else:
			motMasque += "*"
	return motMasque