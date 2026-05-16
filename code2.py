def library_tracker(records):
    library = {}

    for student,book in records:

        if student not in library:
            library[student]= []

        library[student].append(book)
    return library
records = [
    ['Adam','percy jackson'],
    ['Jay','atomic habits'],
    ['alex', 'cherub book 7']
]

result = library_tracker(records)
print(result)