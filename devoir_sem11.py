# Source: https://studium.umontreal.ca/pluginfile.php/10758165/mod_resource/content/2/sem11-devoir-solution.html

from demo_sem9 import read_file

# The function split_lines takes a single parameter which is the text
# contained in a file. It returns an array of texts, each text is the
# content of the lines of the file.

def split_lines(content):
    lines = content.split('\n')
    if lines[-1] == '': lines.pop()
    return lines

# The function read_csv takes a single parameter which is the path
# of a CSV file. It returns an array of arrays of texts representing the
# tabular data in the comma separated file.

def read_csv(path):
    lines = split_lines(read_file(path))
    return list(map(lambda line: line.split(','), lines))

# The procedure show_html takes a single parameter which is
# HTML markup as text. The markup will be shown in the browser.

def show_html(html):
    document.body.innerHTML = html

# The function csv_to_html takes two parameters and returns HTML
# markup as text. The first parameter is tabular data represented as
# an array of arrays of texts. The second parameter is a boolean indicating
# if the first row of the tabular data should be interpreted as the
# labels of the columns. The function returns the HTML markup
# containing the tabular data displayed as a table element.

def csv_to_html(csv_data, has_header):

    padding = '0.3em'

    def cell_html(cell, tag, style):
        return f'  <{tag} style="{style}">\n{cell}  </{tag}>\n'

    def row_html(row, tag, style):
        style += f'padding:{padding};'
        content = ''.join(map(lambda cell: cell_html(cell, tag, style), row))
        return f' <tr>\n{content} </tr>\n'

    def rows_html(rows):
        return ''.join(map(lambda row: row_html(row, 'td', ''), rows))

    if has_header and len(csv_data) > 0:
        body = (row_html(csv_data[0], 'th', 'border-bottom: solid;') +
                rows_html(csv_data[1:]))
    else:
        body = rows_html(csv_data)

    return '<table>\n' + body + '</table>'
