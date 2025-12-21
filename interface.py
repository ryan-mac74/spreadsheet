#  | - - - - - - - - - - - - - - - - - - - - |
#  |  Projet 2 - Programmation 1 (IFT1015)   |
#  | RAMAHERISON MAC WAY KIT Ryan, 20306738  | 
#  |        HUBERT DUBE, 20345239            |
#  | - - - - - - - - - - - - - - - - - - - - |

# Ce fichier fait partie du programme "spreadsheet" et définit
# les opérations sur l'interface telles que les opérations sur
# les colonnes ou sur les rangées de la spreadsheet. Dans la 
# majorité des interactions, interface.py fait appel à spreadsheet.py
# et agit comme lien entre l'interface utilisateur et le code.

import spreadsheet
import codeboot
from devoir_sem11 import split_lines

# État de base du programme

header = []
data = []
groups = []
total = []
selected_cell = None
selected_row = None
selected_col = None
stats_visible = False
is_grouped = False

# Abstraction procédurale pour initialiser l'application (basée sur
# l'exemple dans 'Dével.' sur le site studium du devoir.) Cette
# configuration load le HTML et CSS et initialise une table vide
# de 20 x 40 cellules. Appelle render_table() pour render tout ça.

def init():
    new_sheet_button_clicked()

# Abstraction procédurale pour aller chercher une cellule.
# Cette fonction est le lien entre les indexs et le DOM.

# Entrées : index de rangée, index de colonne
# Sortie(s) : champ HTML de la cellule voulue

def cell(index_ran, index_col):
    selector = f'[data-row="{index_ran}"][data-col="{index_col}"]'
    return document.querySelector(selector)

# Abstraction procédurale pour handle le clic d'une cellule

# Entrées : index de rangée, index de colonne
# Sortie(s) : Aucune, mais on modifie directement classList

def cell_clicked(row_idx, col_idx):
    global selected_cell, selected_row, selected_col
    
    if selected_cell is not None:
        selected_cell.classList.remove('selected')
    
    selected_cell = cell(row_idx, col_idx)
    selected_cell.classList.add('selected')
    selected_row = row_idx
    selected_col = col_idx

    cell_coord = document.querySelector('#selected-cell')
    cell_coord.textContent = f'({selected_row+1}, {selected_col})'

    cell_value = document.querySelector('#cell-editor')
    cell_value.value = selected_cell.textContent

# Abstraction procédurale pour handle la modification d'une cellule

# Entrées : Événement (bouton pressé)
# Sortie(s) : Aucune, mais modifie directement la valeur dans le HTML

def cell_editor_pressed(event):
    global data, header
    
    if event.key != "Enter":
        return
    if selected_row is None or selected_col is None:
        return
    
    value = event.target.value
    if selected_row == -1:
        row_header = 0
        header = spreadsheet.update_cell(header, row_header, selected_col, value)
    else:
        data = spreadsheet.update_cell(data, selected_row, selected_col, value)
            
    render_table()

# Abstraction procédurale pour créer un nouveau tableau vide
# à partir des fonctions 'create_empty_data_header()' et
# 'create_empty_data()' de spreadsheet.py

# Aucune entrée ni sortie

def new_sheet_button_clicked():
    global data, header
    
    header = spreadsheet.create_empty_data_header(20)
    data = spreadsheet.create_empty_data(20, 40)
    
    filename = document.querySelector('#file-name')
    filename.textContent = 'untitled.csv'
    
    handle_clear_stats_button()
    render_table()
    
# Abstraction procédurale qui sauvegarde la table courante dans
# un fichier CSV spécifié par l'utilisateur

# Aucune entrée ni sortie, mais utilise la fonction 'save_data()' de
# spreadsheet.py pour tout transformer les données en fichier CSV.

def save_sheet_button_clicked():
    path = prompt("Chemin du fichier CSV :")
    if path is None:
        return
    
    dir = path.split('/')
    name = dir[-1]
    array_content = [header] + data
    csv_content = spreadsheet.save_data(array_content, path)
    codeboot.download(name, csv_content)
    
    filename = document.querySelector('#file-name')
    filename.textContent = name
    
# Abstraction procédurale qui ajoute une ligne avant la ligne courante

def add_row_before_button_clicked():
    global data
    
    if selected_row is None:
        return
    
    data = spreadsheet.create_new_row(data, selected_row)
    render_table()
    
# Abstraction procédurale qui ajoute une ligne après la ligne courante

def add_row_after_button_clicked():
    global data
    
    if selected_row is None:
        return
    
    data = spreadsheet.create_new_row(data, selected_row + 1)
    render_table()
    
# Abstraction procédurale qui ajoute une colonne avant la colonne courante

def add_column_before_button_clicked():
    global data, header
    
    if selected_col is None:
        return
    
    header = spreadsheet.create_new_header_column(header, selected_col)
    data = spreadsheet.create_new_column(data, selected_col)
    render_table()
    
# Abstraction procédurale qui ajoute une colonne après la colonne courante

def add_column_after_button_clicked():
    global data, header
    
    if selected_col is None:
        return
    
    header = spreadsheet.create_new_header_column(header, selected_col + 1)
    data = spreadsheet.create_new_column(data, selected_col + 1)
    render_table()
    
# Abstraction procédurale qui supprime la ligne sélectionnée

def delete_row_button_clicked():
    global data
    
    if selected_row is None:
        return
    
    data = spreadsheet.delete_row(data, selected_row)
    render_table()
    
# Abstraction procédurale qui supprime la colonne sélectionnée

def delete_column_button_clicked():
    global data, header
    
    if selected_col is None:
        return
    
    header = spreadsheet.delete_header_column(header, selected_col)
    data = spreadsheet.delete_column(data, selected_col)
    render_table()
    
# Abstraction procédurale qui calcule la somme pour chaque colonnes
# en faisant appel à la fonction 'get_sum()' de spreadsheet.py
# les affiche dans une nouvelle ligne 'statistiques'

def sum_button_clicked():
    global total, stats_visible, is_grouped
    
    if not is_grouped:
        handle_totals(data)
        show_stats(total)
    else:
        stats_visible = True
        render_groups(groups, False)
    
    handle_clear_stats_button()

# Abstraction procédurale qui enlève la ligne des statistiques
# affichés précédemment

def clear_stats_button_clicked():
    clear_stats()
    handle_clear_stats_button()
    
# Abstraction procédurale qui regroupe les lignes par rapport
# à la valeur d'une cellule par colonne

def group_by_button_clicked():
    global data, groups, is_grouped

    clear_stats()
    handle_clear_stats_button()
    
    if selected_col is None:
        return

    if is_grouped:
        is_grouped = False
        groups = []
        render_table()
    else:
        is_grouped = True
        groups = spreadsheet.get_group_by(data, selected_col)
        render_groups(groups)
    
# > ------------------------------------------------- >
#                  Fonctions 'helper'

# Abstraction procédurale pour update le tableau HTML

# On peut analyser ces procédures simplement en regardant
# chaque élément HTML à créer

# thead : header
# tbody : data
# tr : table row
# th : table head
# td : table element

def render_table():
    cell_editor = document.querySelector('#cell-editor')
    cell_editor.value = ''
    table = document.querySelector('#spreadsheet')
    table.innerHTML = ''

    create_thead(header)
    create_tbody(data)

def create_thead(data):
    r = -1
    table = document.querySelector('#spreadsheet')
    thead = document.createElement('thead')
    tr = document.createElement('tr')
    
    for c in range(len(data)):
        col_name = data[c]
        th = document.createElement('th')
        th.textContent = col_name
        th.setAttribute('data-row', r)
        th.setAttribute('data-col', c)
        th.onclick = lambda e, rr=r, cc=c: cell_clicked(rr, cc)
        tr.appendChild(th)
    
    thead.appendChild(tr)
    table.appendChild(thead)

def create_tbody(data):
    table = document.querySelector('#spreadsheet')
    tbody = document.createElement('tbody')
    
    for r in range(len(data)):
        row = data[r]
        tr = document.createElement('tr')
        
        for c in range(len(row)):
            value = row[c]
            td = document.createElement('td')
            td.textContent = value
            td.setAttribute('data-row', r)
            td.setAttribute('data-col', c)
            td.onclick = lambda e, rr=r, cc=c: cell_clicked(rr, cc)
            tr.appendChild(td)
        
        tbody.appendChild(tr)
    table.appendChild(tbody)
    
# Abstraction procédurale pour render seulement un ou des groupes
# Cette procédure est une variante de render_table()

def render_groups(groups, is_last_row = True):
    table = document.querySelector('#spreadsheet')
    table.innerHTML = ''
    
    create_thead(header)
    tbody = document.createElement('tbody')
    
    for group in groups:
        value = group[0][selected_col]
        group_tr = document.createElement('tr')
        group_th = document.createElement('th')
        group_th.textContent = f'Groupe: {value}'
        group_th.setAttribute('colspan', len(header))
        group_tr.appendChild(group_th)
        tbody.appendChild(group_tr)

        for row in group:
            tr = document.createElement('tr')
            
            for c in range(len(row)):
                val = row[c]
                td = document.createElement('td')
                td.textContent = val

                if c == selected_col:
                    td.style.backgroundColor = "#e8eefa"
                
                tr.appendChild(td)
            tbody.appendChild(tr)

        if not is_last_row:
            handle_totals(data)
            
            sum_tr = document.createElement('tr')
            sum_tr.classList.add('stats-row')
            
            for val in total:
                sum_td = document.createElement('td')
                sum_td.style.backgroud = "#cdcdcd"
                sum_td.textContent = val
                sum_tr.appendChild(sum_td)
            
            tbody.appendChild(sum_tr)
        table.appendChild(tbody)

    if is_last_row:
        table.appendChild(tbody)

# Abstraction procédurale pour aficher les stastistiques.
# Ici, on appelle stats avec une seule valeur mais avec cette manière,
# la fonction est modulaire et adaptable pour du développement futur,
# exemple ajouter d'autres statistiques que la somme de la colonne.
    
def show_stats(values):
    global stats_visible
    clear_stats()
    
    table = document.querySelector('#spreadsheet')
    tbody = table.querySelector('tbody')
    tr = document.createElement('tr')
    tr.classList.add('stats-row')
    
    for val in values:
        td = document.createElement('td')
        td.style.backgroud = "#cdcdcd"
        td.textContent = val
        tr.appendChild(td)
    
    tbody.appendChild(tr)
    stats_visible = True
    
# Abstraction procédurale pour clear les statistiques

def clear_stats():
    global stats_visible
    
    rows = document.querySelectorAll('.stats-row')
    
    for row in rows:
        row.remove()
    
    stats_visible = False

# Abstraction procédurale pour handle le calcul des totals
# pour chaque colonne

def handle_totals(data):
    global total
    total = []
    
    for col_idx in range(len(header)):
        sum = spreadsheet.get_sum(data, col_idx)
        
        if sum is None:
            total.append("NaN")
        else:
            total.append(str(sum))

# Abstraction procédurale pour handle la visibilité de
# "#clear-stats-button"

def handle_clear_stats_button():
    clear_btn = document.querySelector('#clear-stats-button')
    
    if stats_visible:
        clear_btn.disabled = False
    else:
        clear_btn.disabled = True

# Abstraction procédurale pour render_table() à partir du contenu
# d'un fichier csv existant

def drop_file(files):
    global data, header
    
    for file in files:
        name = file.filename
        content = file.content

        filename = document.querySelector('#file-name')
        filename.textContent = name
        
        new_data = []
        lines = split_lines(content)
        
        for line in lines:
            row = line.split(',')
            new_data.append(row)

        header = new_data[0]
        data = new_data[1:]

        render_table()

codeboot.add_file_drop_handler(document.querySelector('body'), drop_file)
init() # run the web app
