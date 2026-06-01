"""Ce fichier contient le jeu du pendu. Il s'appuie sur les fichiers fonctions.py et donnees.py"""

from donnees import *
from fonctions import *
import os

# On récupère les scores de la partie.
scores = recupererScore()

# On récupère le nom de l'utilisateur.
utilisateur = recupererNomUtilisateur()

# Si l'utilisateur n'a pas encore de score, on l'ajoute.
if utilisateur not in scores.keys():
	scores[utilisateur] = 0 	# Et oui... On a bien dit 0 point s'il est nouveau...

# On définit une variable qui va nous permettre de quitter ou non la partie...
continuerPartie = 'o'

while continuerPartie != 'n':
	print(f"Joueur {utilisateur}: {scores[utilisateur]} point(s)")
	motATrouver = choisirMot()
	lettresTrouvees = set()
	motTrouve = recupererMotMasque(motATrouver, lettresTrouvees)
	nbChances = NombreChances
	while motATrouver != motTrouve and nbChances > 0:
		print(f"mot à trouver: {motTrouve}, encore {nbChances} chances.")
		lettre = recupererLettre()
		if lettre in lettresTrouvees:	# Si la lettre a déjà été choisie..;
			print(f"Vous avez déjà choisi la lettre {lettre}. Tentez autre chose...")
		elif lettre in motATrouver:		# La lettre est dans le mot à trouver...
			print("Bien joué !")
		else:
			nbChances-=1
			print("Désolé mais cette lettre ne se trouve pas du tout dans le mot à trouver...")
		lettresTrouvees.add(lettre)
		motTrouve = recupererMotMasque(motATrouver, lettresTrouvees)

	# On va maintenant vérifier si on a trouvé le mot et si nos chances sont épuisées...

	if motATrouver == motTrouve:
		print(f"Félicitations {utilisateur} ! Vous avez trouvé le mot !")
	else:
		print("PENDU ! Vous avez perdu !!!")
		print(f"Le mot à trouver était {motATrouver}")

	# On met à jour le score de l'utilisateur.
	scores[utilisateur] += nbChances
	continuerPartie = input("Souhaitez-vous continuer la partie ? (O/N)")
	continuerPartie = continuerPartie.lower()
	if os.name == 'nt':
		os.system('cls')
	else:
		os.system('clear')

# La partie est finie... On enregistre les scores...
enregistrerScore(scores)

print(f"Vous finissez le jeu avec {scores[utilisateur]} point(s).")