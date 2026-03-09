import re

def count_loops(code):

    # detect 'for' and 'while'
    for_loops = len(re.findall(r'\bfor\b', code))
    while_loops = len(re.findall(r'\bwhile\b', code))

    total_loops = for_loops + while_loops

    return total_loops