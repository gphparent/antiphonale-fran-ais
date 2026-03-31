import os
import re

# Dossier contenant vos fichiers .tex
DIRECTORY = './psaumes'

oe_replacements = {
    'boeuf': 'bœuf', 'boeufs': 'bœufs', 'coeur': 'cœur', 'coeurs': 'cœurs',
    'foetus': 'fœtus', 'noeud': 'nœud', 'oeil': 'œil', 'oesophage': 'œsophage',
    'oeuf': 'œuf', 'oeufs': 'œufs', 'oeuvre': 'œuvre', 'oeuvres': 'œuvres',
    'soeur': 'sœur', 'soeurs': 'sœurs', 'voeu': 'vœu', 'moeurs': 'mœurs',
    'soeurette': 'sœurette', 'voeux': 'vœux'
}

def format_content(content):
    # 1. Remplacer * par ~\psstar{} et +/† par ~\pscross{}
    content = content.replace('*', '~\\psstar{}')
    content = content.replace('+', '~\\pscross{}')
    content = content.replace('†', '~\\pscross{}')

    # 2. Remplacer les mots 'oe'
    for word, replacement in oe_replacements.items():
        # \b assure qu'on remplace le mot exact (pas à l'intérieur d'un autre mot)
        pattern = r'\b' + word + r'\b'
        content = re.sub(pattern, replacement, content)

    # 3. Remplacer l'espace devant : par ~:
    content = content.replace(' :', '~:')
    # Nettoyer les doubles tildes potentiels
    content = content.replace(' ~', '~')

    # 4. Ajouter \item au début de chaque ligne non vide qui n'en a pas
    lines = content.splitlines()
    new_lines = []
    for line in lines:
        stripped = line.strip()
        if stripped and not stripped.startswith('\\item'):
            new_lines.append(f'\\item {line}')
        else:
            new_lines.append(line)
            
    return '\n'.join(new_lines)

def process_files():
    if not os.path.exists(DIRECTORY):
        print(f"Le dossier {DIRECTORY} n'existe pas.")
        return

    for filename in os.listdir(DIRECTORY):
        if filename.endswith('.tex'):
            path = os.path.join(DIRECTORY, filename)
            
            # Lecture du fichier
            with open(path, 'r', encoding='utf-8') as f:
                data = f.read()

            # Transformation
            new_data = format_content(data)

            # Écriture du fichier modifié
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_data)
            
            print(f"Traité : {filename}")

if __name__ == "__main__":
    process_files()