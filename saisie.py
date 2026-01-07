# fonction qui gere la saisie de identifiants
def numerique(chaine):
    for c in chaine:
        if c < '0' or c > '9':
            return False
    return True
# fonction qui gerer la saisie des nom et prenom
def alphabetique(chaine):
    for c in chaine:
        if (c < 'A' or c > 'Z') and (c < 'a' or c > 'z') :
            return False
    return True

