#Script pour analyser des logs 

#Import de la fonction datetime
from datetime import datetime

#Vérifier que le fichier existe
def analyser_logs():

    #Si le fichier existe:
    try:

        #Création de l'entête
        print("=" * 45)
        print("          Analyseur de logs")
        print("=" * 45)
        print("             Version 1.1")
        print("=" * 45)

        #Initialisation de la date du jour
        debut = datetime.now()

        #Affichage du moment du lancement du script
        print(f"Lancement du script : {debut.strftime('%d/%m/%Y à %H:%M:%S')}")
        print("=" * 45)
        print()

        #Initialisation des compteurs
        nb_erreurs = 0

        #Ouverture du fichier
        with open ('logs.txt', "r") as fichier:
            #Analyse de chaque ligne du fichier
            for ligne in fichier:
                #Impression de la ligne si une erreur a été trouvée
                if "Erreur" in ligne:
                    print(f"Erreur trouvée: {ligne}")
                    print()
                    #Ajout de chaque erreur au compteur et affichage du nombre d'erreurs
                    nb_erreurs += 1
        print(f"Nombre d'erreurs: {nb_erreurs}")

            #Commentaire en fonction du nombre d'erreurs
        if nb_erreurs == 0:
            print("Tout va bien.")
            print()
        elif nb_erreurs <= 2:
            print("A surveiller")
            print()
        elif nb_erreurs >= 3:
            print("URGENCE")
            print()

        #Enregistrement de la date de fin d'exécution du script
        fin = datetime.now()

        #Calcul du temps passé à exécuter le script et affichage de ce temps
        duree = fin - debut
        print(f"Temps d'exécution: {duree}")

        #On ouvre un nouveau fichier dans lequel apparaitra le compte-rendu
        with open("rapport.txt", "w") as rapport:
            rapport.write("    Analyseur de logs - Rapport d'analyse\n")
            rapport.write("                 Version 1.1\n")
            rapport.write("="*45 +"\n")
            rapport.write(f"Lancement : {debut.strftime('%d/%m/%Y à %H:%M:%S')}\n")
            rapport.write("="*45+"\n")
            rapport.write(f"Nombre d'erreurs : {nb_erreurs}\n")
            rapport.write("="*45+"\n")
            if nb_erreurs == 0:
                rapport.write("Tout va bien.\n")
            elif nb_erreurs <= 2:
                rapport.write("A surveiller\n")
            elif nb_erreurs >= 3:
                rapport.write("URGENCE\n")
            rapport.write("=" * 45 + "\n")
            rapport.write(f"Temps d'exécution : {duree}\n")


    #Si le fichier n'existe pas :
    except FileNotFoundError:
        print("Fichier introuvable")

analyser_logs()
