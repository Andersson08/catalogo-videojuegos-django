from django.shortcuts import render


videojuegos = [
    {
        'id': 1,
        'nombre': 'Grand Theft Auto V',
        'genero': 'Acción',
        'precio': 80000,
        'stock': 5,
        'desarrollador': {
            'nombre': 'Rockstar Games',
            'pais': 'Estados Unidos'
        }
    },
    {
        'id': 2,
        'nombre': 'Minecraft',
        'genero': 'Aventura',
        'precio': 70000,
        'stock': 0,
        'desarrollador': {
            'nombre': 'Mojang Studios',
            'pais': 'Suecia'
        }
    },
    {
        'id': 3,
        'nombre': 'FIFA 25',
        'genero': 'Deportes',
        'precio': 90000,
        'stock': 8,
        'desarrollador': {
            'nombre': 'EA Sports',
            'pais': 'Estados Unidos'
        }
    },
    {
        'id': 4,
        'nombre': 'Red Dead Redemption 2',
        'genero': 'Acción y aventura',
        'precio': 95000,
        'stock': 0,
        'desarrollador': {
            'nombre': 'Rockstar Games',
            'pais': 'Estados Unidos'
        }
    }
]


def lista(request):
    return render(request, 'catalogo/lista.html', {
        'videojuegos': videojuegos
    })


def detalle(request, id):
    juego = next(
        (juego for juego in videojuegos if juego['id'] == id),
        None
    )

    return render(request, 'catalogo/detalle.html', {
        'juego': juego
    })