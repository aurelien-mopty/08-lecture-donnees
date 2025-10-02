FILENAME = "listes.csv"
#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(FILENAME, mode='r', encoding='utf8') as f:
        for ligne in f:
            nombre=ligne.strip().split(";")
            nombre=[int(x) for x in nombre]
            l.append(nombre)
    return l

def get_list_k(data, k):
    """retourne la kième liste

    Args:
        data (list): liste de listes retournée par read_data()
        k (int): indice de la kième liste

    Returns:
         l (list): la kième liste 
    """
    return data[k]

def get_first(l):
    """retourne le premier élément de la liste

    Args:
        l (list): liste à tester

    Returns:
         (int): le premier élément de la liste 
    """
    return l[0]

def get_last(l):
    """retourne le dernier élément de la liste

    Args:
        l (list): liste à tester

    Returns:
         (int): le dernier élément de la liste 
    """
    return l[-1]

def get_max(l):
    """retourne le maximum de la liste

    Args:
        l (list): liste à tester

    Returns:
         (int): le maximum de la liste 
    """
    return max(l)

def get_min(l):
    """retourne le minimum de la liste

    Args:
        l (list): liste à tester

    Returns:
         (int): le minimum de la liste 
    """
    return min(l)

def get_sum(l):
    """retourne la somme de la liste

    Args:
        l (list): liste à tester

    Returns:
         (int): la somme de la liste 
    """
    return sum(l)

#### Fonction principale'''


def main():
    """fait appel aux fonctions secondaires pour vérifier leur bon fonctionnement
    """
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
