from saisie import  alphabetique

apprenants = {}
# declaraction dun variable globe pour gerer les id automatique
id_automatique=1

# fonction ajouter un apprenant
def ajouter_apprenant():
    # while True:
    #     identifiant = input("Identifiant (numérique) : ")
    #     if identifiant == "":
    #         print("Identifiant vide.")
    #     elif not numerique(identifiant):
    #         print("Identifiant doit être numérique.")
    #     elif identifiant in apprenants:
    #         print("Identifiant déjà existant.")
    #      elif identifiant < 0:
    #           print("identifiant ne doit pas pas etre negatif") 
    #     else:
    #         break

    # utlisation de la variable globale en 
    global id_automatique 
    # controleur la saisie des nom
    while True:
        #  utlisation de strip et lower permettent respectivemeent de tenir compte des amjuscule
        #  que minuscule et aussi de ignore les espace
        nom = input("Nom : ").replace(" ","").lower()
        if nom == "":
            print("Nom vide.")
        elif not alphabetique(nom):
            print("Nom doit contenir seulement des lettres.")
        else:
            break
    # controler la saisie prenom
    while True:
        prenom = input("Prénom : ").replace(" ","").lower()
        if prenom == "":
            print("Prénom vide.")
        elif not alphabetique(prenom):
            print("Prénom doit contenir seulement des lettres.")
        else:
            break
    
    while True:
      try:
        promo = input("Promo (ex: devweb:P4) : ").replace(" ","")
        mot, niveau = promo.split(":")
        if mot.isalpha() and niveau != "":
            break
        print("Promo invalide ! Exemple : devweb:P4")
      except:
        print("Promo invalide ! Exemple : devweb:P4")

        # recuperer indentifiant
    identifiant=int(id_automatique)
    # ajouter dans un dictionnaire
    apprenants[identifiant] = {
        "nom": nom,
        "prenom": prenom,
        "promo": promo,
        "presence": ""
    }

    print("Apprenant ajouté avec succès.\n")
    # incremanter l identifiants
    id_automatique+=1


# supprimer un apprenants
def supprimer_apprenants():
    if len(apprenants)== 0:
        print("Aucun apprenants enregistrer")
        return
    affichage()
    identifiant=input("donner votre l' identifiant")
    if not identifiant.isdigit():
        print("l' identifiant doit etre des chiffres")
        return
    identifiant=int(identifiant)
    if identifiant in apprenants:
        del apprenants[identifiant]
        print( "ID:", identifiant,
            "-Prénom", apprenants["prenom"],
            "-Nom",apprenants["nom"],
            "-Promo", apprenants["promo"], "supprimer avec success"
            ,"-presence" ,apprenants["presence"]
        )
    else:
        print("identifiant n' existe pas") 

# Modifier un apprenants
def modifier_apprenant():
    if len(apprenants)== 0:
        print("Aucun apprenants enregistrer")
        return
    afficher_identifiant()
    identifiant=input("donner votre l' identifiant")
    if not identifiant.isdigit():
        print("l' identifiant doit etre des chiffres")
        return
    if identifiant not in apprenants:
        print("identifant introuvable") 
        return
    identifiant=int(identifiant)
    apprenant=apprenants[identifiant]

    print("modifier maintenat") 

    nom=input("donner le nom nouveau:  ").replace(" ","").lower()
    if nom != "" and alphabetique(nom):
        apprenant["nom"]=nom

    prenom=input("donner le prenom nouveau: ").replace(" ","").lower()    
    if prenom != "" and alphabetique(prenom):
        apprenant["prenom"]=prenom
    
    promo=input("donner la nouvelle promotion : ").replace(" ","")
    if promo != "" and ":" in promo:
        mot, niveau = promo.split(":")
        if mot.isalpha() and niveau != "":
            apprenant["promo"] = promo
    print("les information de l apprenant sont modifier avec succes")

# Affichage par promotion
def Affichage_par_promo():
    if len(apprenants) == 0:
        print("Aucun apprenant enregistré.")
        return

    afficher_promotions()

    while True:
       try:
        promo_chercher = input("Promo (ex: devweb:P4) : ").replace(" ", "")
        mot, niveau = promo_chercher.split(":")
        if mot.isalpha() and niveau != "":
            break
        print("Promo invalide ! Exemple : devweb:P4")
       except:
        print("Promo invalide ! Exemple : devweb:P4")

    existe = False
    for identifiant, apprenant in apprenants.items():
        if apprenant["promo"] == promo_chercher:
            print(
                "ID:", identifiant,
                "-Prénom", apprenant["prenom"],
                "-Nom", apprenant["nom"],
                "-Promo", apprenant["promo"],
                "-Présence", apprenant["presence"]
            )
            existe = True

    if not existe:
        print("Aucun apprenant pour cette promotion.")

def afficher_apprenant_par_promo():
    if len(apprenants) == 0:
        print("Aucun apprenant enregistré.")
        return
    afficher_promotions()
    while True:
      try:
        promo_recherche = input("Promo (ex: devweb:P4) : ").replace(" ", "")
        mot, niveau = promo_recherche.split(":")
        if mot.isalpha() and niveau != "":
            break
        print("Promo invalide ! Exemple : devweb:P4")
      except:
        print("Promo invalide ! Exemple : devweb:P4")

    existe = False
    for apprenant in apprenants.values():
        if apprenant["promo"] == promo_recherche:
            existe = True
            break

    if not existe:
        print("Aucun apprenant trouvé pour cette promotion.")
        return
    affichage()        
    identifiant = input("Entrer l'identifiant de l'apprenant : ")
    if not identifiant.isdigit():
        print("Identifiant invalide.")
        return

    identifiant = int(identifiant)

    if identifiant not in apprenants:
        print("Identifiant introuvable.")
        return

    apprenant = apprenants[identifiant]

    if apprenant["promo"] != promo_recherche:
        print("Cet apprenant ne trouver pas sur cette promotion .")
        return

    print("\n---- Informations de l'apprenant ----")
    print("ID       :", identifiant)
    print("Prénom   :", apprenant["prenom"])
    print("Nom      :", apprenant["nom"])
    print("Promo    :", apprenant["promo"])
    print("Présence :", apprenant["presence"])


# fonction pour engristrer la présence d' un apprents a travres sont identifiants  
def enregistrer():
    if len(apprenants) == 0:
        print("Aucun apprenant enregistré.")
        return
    affichage()
# demander l apprenants sont identifiants
    identifiant = input("Donner l'identifiant de l'apprenant : ")
# controler la saisie
    if not identifiant.isdigit():
        print("Identifiant doit être numérique.")
        return

    identifiant = int(identifiant) 
# vrifier si identifiants est dans le dictionaire apprenants
    if identifiant not in apprenants:
        print("Identifiant introuvable.")
        return

    apprenant = apprenants[identifiant]

    print("\nInformations de l'apprenant")
    print("ID     :", identifiant)
    print("Prénom :", apprenant["prenom"])
    print("Nom    :", apprenant["nom"])
    print("Promo  :", apprenant["promo"])
# marquer la presence
    while True:
        presence = input("Présent ou absent : ").replace(" ","").lower()

        if presence in ["present", "absent"]:
            apprenant["presence"] = presence
            print("Présence enregistrée avec succès.")
            break
        else:
            print("Saisir seulement 'present' ou 'absent'.")


#  Affichage de tout les appraenants
def affichage():
    if len(apprenants) == 0:
        print("Aucun apprenant enregistré.")
        return

    print("---- Liste des apprenants ----")
    for identifiant, apprenant in apprenants.items():
        print(
            "ID:", identifiant,
            "-Prénom", apprenant["prenom"],
            "-Nom",apprenant["nom"],
            "-Promo", apprenant["promo"],
            "-Présence", apprenant["presence"]
        )   
        
 # Affichage des apprenants presentes   

def afficher_presents():
    print("******* Apprenants présents *******")
    trouve = False

    for identifiant, apprenant in apprenants.items():
        if apprenant["presence"] == "present":
            print(
                "ID:", identifiant,
                "-Prénom", apprenant["prenom"],
               "-Nom" ,apprenant["nom"],
                "-Promo", apprenant["promo"]
            )
            trouve = True

    if not trouve:
        print("Aucun apprenant présent.")

# Affichage des apprenants absents 
def afficher_absents():
    print("---- Apprenants absents ----")
    trouve = False

    for identifiant, apprenant in apprenants.items():
        if apprenant["presence"] == "absent":
            print( 
                "ID:", identifiant,
                "-Prénom:", apprenant["prenom"],
               "-Nom:" ,apprenant["nom"],
                "-Promo:", apprenant["promo"]
            )
            trouve = True

    if not trouve:
        print("Aucun apprenant absent.")

#  le taux total de présence
def taux_total():
    total_apprenants = len(apprenants)

    if total_apprenants == 0:
        print("Aucun apprenant enregistré.")
        return

    compteur = 0
    for apprenant in apprenants.values():
        if apprenant["presence"] == "present":
            compteur += 1

    taux = (compteur * 100) / total_apprenants
    print("Taux de présence :", taux, "%")
# fonction afficher les promotion
def afficher_promotions():
    if len(apprenants) == 0:
        print("Aucun apprenant enregistré.")
        return

    promotions = []

    for apprenant in apprenants.values():
        if apprenant["promo"] not in promotions:
            promotions.append(apprenant["promo"])

    print("---- Liste des promotions ----")
    for promo in promotions:
        print("-", promo)
# identifiants
def afficher_identifiant():
    if len(apprenants) == 0:
        print("Aucun apprenant enregistré.")
        return

    identifiants = []

    for apprenant in apprenants.values():
        if apprenant["identifiant"] not in identifiants:
            identifiants.append(apprenant["identifiant"])

    print("---- Liste des identifiants existe pour rechercher ----")
    for id in identifiants:
        print("-", id)
# fonction pour réinitialiser les présence
def reinitilaiser_presence():
    if len(apprenants)==0:
        print("Aucun apprenats enregistrer")
        return
    for apprenant in apprenants:
        apprenant["presence"] = " "
    print("tout les appartenants sont reinitialisés")    