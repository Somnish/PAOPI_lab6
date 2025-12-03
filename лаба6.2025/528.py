barsik = {
    'species': 'cat',
    'owner': 'Jim'
}

rex = {
    'species': 'dog',
    'owner': 'Alex'
}

kesha = {
    'species': 'parrot',
    'owner': 'Elena'
}

pets = [barsik, rex, kesha]

for pet in pets:
    print(f"{pet['owner']} is the" 
    f" owner of a pet - a {pet['species']}.")