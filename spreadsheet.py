#  | - - - - - - - - - - - - - - - - - - - - |
#  |  Projet 2 - Programmation 1 (IFT1015)   |
#  | RAMAHERISON MAC WAY KIT Ryan, 20306738  | 
#  |        HUBERT DUBE, 20345239            |
#  | - - - - - - - - - - - - - - - - - - - - |

# This file is part of the "spreadsheet" program and defines
# operations on the spreadsheet data like adding or deleting
# rows/columns, updating cells, saving or loading CSV files,
# and computing statistics (grouping and summing). These
# functions are used in "interface.py" to manipulate the
# datas based on user interactions

def save_data(data, file_path):
    """
    Save the spreadsheet data to a CSV file at file_path

    Args:
        data (list): The spreadsheet data to save
        file_path (str): The path to the CSV file

    Returns:
        str: The saved spreadsheet data in text format
    """

    lines = []

    for row in data:
        texts = []

        for cell in row:
            texts.append(str(cell))

        line = ','.join(texts)
        lines.append(line)

    text = '\n'.join(lines)
    write_file(file_path, text)

    return text

def csvtxt_to_data(csvtext):
    """
    Convert the CSV text into a spreadsheet data

    Args:
        csvtext (str): The CSV text to convert

    Returns:
        list: The converted spreadsheet data
    """

    data = []
    lines = csvtext.split('\n')

    for line in lines:
        if len(line) > 0:
            cols = line.split(',')
            data.append(cols)

    return data

def create_empty_data_header(num_cols):
    """
    Create an empty header with num_cols columns in 'Colonne x' format
    where x is the number of the column starting from 1

    Args:
        num_cols (int): The number of columns

    Returns:
        list: The created header
    """
    
    header = []
    
    for i in range(num_cols):
        header.append('Colonne ' + str(i+1))
    
    return header

def create_empty_data(num_cols, num_rows):
    """
    Create an empty data with num_cols columns and num_rows rows

    Args:
        num_cols (int): The number of columns
        num_rows (int): The number of rows

    Returns:
        list: The created data
    """

    data = []
    
    for _ in range(num_rows):
        row = []
        
        for _ in range(num_cols):
            row.append('')
        
        data.append(row)
    
    return data

def create_new_header_column(header, col_idx):
    """
    Create a new header with a new column at col_idx named 'Colonne x'
    where x is the number of the new column

    Args:
        header (list): The original header
        col_idx (int): The index of the new column

    Returns:
        list: The new header with the new column
    """

    if not check_index_validity(header, col_idx, True, True):
        return None # invalid index
    
    new_header = header.copy()
    name = 'Colonne ' + str(col_idx+1)
    new_header.insert(col_idx, name)

    return new_header

def create_new_column(data, col_idx):
    """
    Create a new data with a new column at col_idx
    where the new column cells are empty strings

    Args:
        data (list): The original data
        col_idx (int): The index of the new column

    Returns:
        list: The new data with the new column
    """

    if len(data) == 0:
        return None

    if not check_index_validity(data, col_idx, False, True):
        return None # invalid index

    new_data = []

    for row in data.copy():
        row_copy = row.copy()
        row_copy.insert(col_idx, '')
        new_data.append(row_copy)

    return new_data
    
def create_new_row(data, row_idx):
    """
    Create a new data with a new row at row_idx
    where the new row cells are empty strings

    Args:
        data (list): The original data
        row_idx (int): The index of the new row

    Returns:
        list: The new data with the new row
    """

    if not check_index_validity(data, row_idx, True, True):
        return None # invalid index

    num_rows = len(data)

    if num_rows > 0:
        num_cols = len(data[0])
    else:
        num_cols = 0

    new_data = []
    new_row = []

    for row in data.copy():
        row_copy = row.copy()
        new_data.append(row_copy)
    
    for _ in range(num_cols):
        new_row.append('')

    new_data.insert(row_idx, new_row)

    return new_data

def delete_header_column(header, col_idx):
    """
    Create a new header with the column at col_idx deleted

    Args:
        header (list): The original header
        col_idx (int): The index of the column to delete

    Returns:
        list: The new header with the deleted column
    """

    if not check_index_validity(header, col_idx, True):
        return None # invalid index

    new_header = header.copy()
    new_header.pop(col_idx)

    return new_header

def delete_column(data, col_idx):
    """
    Create a new data with the column at col_idx deleted
    
    Args:
        data (list): The original data
        col_idx (int): The index of the column to delete

    Returns:
        list: The new data with the deleted column
    """

    if not check_index_validity(data, col_idx):
        return None # invalid index

    new_data = []

    for row in data.copy():
        row_copy = row.copy()
        row_copy.pop(col_idx)
        new_data.append(row_copy)

    return new_data

def delete_row(data, row_idx):
    """
    Create a new data with the row at row_idx deleted
    
    Args:
        data (list): The original data
        row_idx (int): The index of the row to delete

    Returns:
        list: The new data with the deleted row
    """

    if not check_index_validity(data, row_idx, True) or row_idx < 0:
        return None # invalid index

    num_rows = len(data)
    new_data = []

    for i in range(num_rows):
        if i != row_idx:
            row_copy = data[i].copy()
            new_data.append(row_copy)

    return new_data

def update_cell(data, row_idx, col_idx, new_value):
    """
    Create a new data with the cell at (row_idx, col_idx) updated
    with new_value
    
    Args:
        data (list): The original data
        row_idx (int): The row index of the cell to update
        col_idx (int): The column index of the cell to update
        new_value (str): The new value to set in the cell

    Returns:
        list: The new data with the updated cell    
    """

    if list(data[0]) == data[0]:
        if not check_index_validity(data, row_idx, True):
            return None # invalid index
        
        if not check_index_validity(data, col_idx):
            return None # invalid index

        num_rows = len(data)
        new_data = []

        for i in range(num_rows):
            row_copy = data[i].copy()
            
            if i == row_idx:
                row_copy[col_idx] = new_value
            
            new_data.append(row_copy)

        return new_data

    else:
        if not check_index_validity(data, col_idx, True):
            return None # invalid index

        new_data = data.copy()
        new_data[col_idx] = str(new_value)
        
        return new_data

def get_sum(data, col_idx):
    """
    Get the sum of the numeric values in the column at col_idx in data
    
    Args:
        data (list): The spreadsheet data
        col_idx (int): The column index to sum

    Returns:
        float: The sum of the values in the column
    """

    if not check_index_validity(data, col_idx):
        return None # invalid index
    
    sum = 0.0
    for row in data:
        val = row[col_idx]

        if val.isdecimal() or len(val.split('.')) == 2:
            sum += float(val)
        else:
            return 'NaN'

    return sum

def get_group_by(data, col_idx):
    """
    Get the groups of unique values in column at col_idx
    where each group contains the rows with the same value in that column
    
    Args:
        data (list): The spreadsheet data
        col_idx (int): The column index to group by

    Returns:
        list: The groups of rows with the same value in the column
    """

    if not check_index_validity(data, col_idx):
        return None # invalid index

    groups = []

    for row in data:
        key = row[col_idx]

        for group in groups:
            if group[0][col_idx] == key:
                group.append(row)
                break
        else:
            groups.append([row])

    return groups

def check_index_validity(tab, index, is_list = False, allow_len = False):
    """
    Check if the index is valid for the given tab
    
    Args:
        tab (list): The tab to check
        index (int): The index to check
        is_list (bool): Whether tab is just a list or a list of list
        allow_len (bool): Whether len(tab) is included or not

    Returns:
        bool: True if the index is valid, False otherwise
    """

    if index < 0:
        return False

    if is_list:
        length = len(tab)
    else:
        if len(tab) == 0:
            length = 0
        else:
            length = len(tab[0])

    if allow_len:
        return index <= length
    else:
        return index < length

# Tests on all functions defined in this script

def spreadsheet_test():
    # csvtxt_to_data
    assert csvtxt_to_data("a,b,c\n1,2,3") == [["a","b","c"],["1","2","3"]]
    assert csvtxt_to_data("") == []
    assert csvtxt_to_data("x,y\n") == [["x","y"]]

    # create_empty_data_header
    assert create_empty_data_header(0) == []
    assert create_empty_data_header(1) == ["Colonne 1"]
    assert create_empty_data_header(3) == ["Colonne 1","Colonne 2","Colonne 3"]

    # create_empty_data
    assert create_empty_data(0, 0) == []
    assert create_empty_data(2, 1) == [["",""]]
    assert create_empty_data(2, 2) == [["",""],["",""]]

    # create_new_header_column
    h = ["A","B","C"]
    assert create_new_header_column(h, 0) == ["Colonne 1","A","B","C"]
    assert create_new_header_column(h, 2) == ["A","B","Colonne 3","C"]
    assert create_new_header_column(h, 5) is None

    # create_new_column
    d = [["1","2"],["3","4"]]
    assert create_new_column(d, 0) == [["","1","2"],["","3","4"]]
    assert create_new_column(d, 2) == [["1","2",""],["3","4",""]]
    assert create_new_column(d, 5) is None

    # create_new_row
    d = [["a","b"],["c","d"]]
    assert create_new_row(d, 0) == [["",""],["a","b"],["c","d"]]
    assert create_new_row(d, 2) == [["a","b"],["c","d"],["",""]]
    assert create_new_row(d, 5) is None

    # delete_header_column
    h = ["A","B","C"]
    assert delete_header_column(h, 0) == ["B","C"]
    assert delete_header_column(h, 2) == ["A","B"]
    assert delete_header_column(h, 5) is None

    # delete_column
    d = [["1","2","3"],["4","5","6"]]
    assert delete_column(d, 0) == [["2","3"],["5","6"]]
    assert delete_column(d, 2) == [["1","2"],["4","5"]]
    assert delete_column(d, 5) is None

    # delete_row
    d = [["a"],["b"],["c"]]
    assert delete_row(d, 0) == [["b"],["c"]]
    assert delete_row(d, 2) == [["a"],["b"]]
    assert delete_row(d, 5) is None

    # update_cell
    h = ["A","B"]
    d = [["1","2"],["3","4"]]
    assert update_cell(h, 0, 1, "X") == ["A","X"]
    assert update_cell(h, 0, 0, "Z") == ["Z","B"]
    assert update_cell(h, 0, 5, "Y") is None
    assert update_cell(d, 0, 1, "9") == [["1","9"],["3","4"]]
    assert update_cell(d, 1, 0, "8") == [["1","2"],["8","4"]]
    assert update_cell(d, 5, 0, "7") is None 

    # get_sum
    d = [["1","2"],["3","4"]]
    assert get_sum(d, 0) == 4.0
    assert get_sum(d, 1) == 6.0
    assert get_sum([["1"],["x"]], 0) == "NaN"

    # get_group_by
    d = [["A","1"],["B","1"],["A","2"]]
    g = get_group_by(d, 0)
    assert len(g) == 2
    assert g[0] == [["A","1"],["A","2"]]
    assert g[1] == [["B","1"]]

    # check_index_validity
    assert check_index_validity([[1,2],[3,4]], 0) is True
    assert check_index_validity([[1,2],[3,4]], 2) is False
    assert check_index_validity([], 0) is False

    print("we are so back")

# spreadsheet_test() # debug functions
