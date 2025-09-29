# context processor used to pass the  values for all templates. it allows to define function with request parameter and returns the dictionary.

def categories(request):
    categories=[
        'Programming',
        'Food',
        'Travel'
    ]
    return {'categories':categories}