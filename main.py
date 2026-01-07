from fonction import ajouter_apprenant, affichage,enregistrer,afficher_presents,afficher_absents,taux_total,supprimer_apprenants,modifier_apprenant,Affichage_par_promo,afficher_apprenant_par_promo,reinitilaiser_presence

def menu():
    while True:
        print("\n******** POINTAGE-APPRENANTS *******")
        print("1. Ajouter un apprenant")
        print("2. Enregistrer la présence")
        print("3. modifier un apprenant")
        print("4. supprimer la présence")
        print("5. Afficher tous les apprenants par promotion")
        print("6. Afficher un apprenant par sa promotion")
        print("7. Afficher tous les apprenants")
        print("8. Afficher les apprenants présents")
        print("9. Afficher les apprenants absents")
        print("10. Calculer le taux de présence")
        print("11. reinitiliser les presence")
        print("12. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_apprenant()
        elif choix == "2":
            enregistrer()   
        if choix == "3":
           supprimer_apprenants()
        elif choix == "4":
            modifier_apprenant()
        elif choix == "5":
            Affichage_par_promo()
        elif choix == "6":
            afficher_apprenant_par_promo()
        elif choix == "7":
            affichage()
        elif choix == "8":
           afficher_presents()
        elif choix == "9":
             afficher_absents()
        elif choix == "10":
          taux_total()
        elif choix=="11":
            reinitilaiser_presence()  
        elif choix == "12":
            print("fin du programme")
            break
        else:
            print("Choix invalide.")
menu()            