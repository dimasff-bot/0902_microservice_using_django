import requests
from django.shortcuts import render, redirect

MS_PORT = {
    'MS1': 5051,
    'MS2': 5052,
    'MS3': 5053,
}

# ===================== INDEX =====================
def index(request):
    rows_dba = requests.get("http://localhost:5051/cars").json()
    rows_dbb = requests.get("http://localhost:5053/cars").json()
    return render(request, 'frontend/index.html', {
        'rows_dba': rows_dba,
        'rows_dbb': rows_dbb
    })

# ===================== MICRO SERVICES =====================
def ms1(request):
    rows = requests.get("http://localhost:5051/cars").json()
    return render(request, 'frontend/indexms.html', {
        'rows': rows, 'servermana': 'MS1', 'DB': 'DB-A'
    })

def ms2(request):
    rows = requests.get("http://localhost:5052/cars").json()
    return render(request, 'frontend/indexms.html', {
        'rows': rows, 'servermana': 'MS2', 'DB': 'DB-A'
    })

def ms3(request):
    rows = requests.get("http://localhost:5053/cars").json()
    return render(request, 'frontend/indexms.html', {
        'rows': rows, 'servermana': 'MS3', 'DB': 'DB-B'
    })

# ===================== CREATE =====================
def createcar(request, ms):
    return render(request, 'frontend/createcar.html', {'servermana': ms})

def createcarsave(request, ms):
    if request.method == 'POST':
        payload = {
            'carname': request.POST['carname'],
            'carbrand': request.POST['carbrand'],
            'carmodel': request.POST['carmodel'],
            'carprice': request.POST['carprice'],
            'description': request.POST['description'],
        }

        url = f"http://localhost:{MS_PORT[ms]}/cars"
        requests.post(url, json=payload)

    return redirect(f'/ms{ms[-1]}/')

# ===================== READ =====================
def readcar(request, ms):
    url = f"http://localhost:{MS_PORT[ms]}/cars"
    rows = requests.get(url).json()
    return render(request, 'frontend/readcar.html', {
        'rows': rows,
        'servermana': ms,
        'DB': ms
    })

# ===================== UPDATE =====================
def updatecar(request):
    if request.method == 'POST':
        ms = request.POST['ms']
        car_id = request.POST['id']

        url = f"http://localhost:{MS_PORT[ms]}/cars/{car_id}"
        requests.put(url, json={
            'carname': request.POST['carName'],
            'carbrand': request.POST['carBrand'],
            'carmodel': request.POST['carModel'],
            'carprice': request.POST['carPrice'],
            'description': 'updated from gateway'
        })

        return redirect(f'/ms{ms[-1]}/')

    return render(request, 'frontend/updatecar.html')

# ===================== DELETE =====================
def deletecar(request):
    if request.method == 'POST':
        ms = request.POST['ms']
        car_id = request.POST['id']

        url = f"http://localhost:{MS_PORT[ms]}/cars/{car_id}"
        requests.delete(url)

        return redirect(f'/ms{ms[-1]}/')

    return render(request, 'frontend/deletecar.html')

# ===================== SEARCH =====================
def searchcar(request):
    if request.method == 'POST':
        keyword = request.POST['keyword']
        ms = request.POST['ms']

        url = f"http://localhost:{MS_PORT[ms]}/cars/search?keyword={keyword}"
        rows = requests.get(url).json()

        return render(request, 'frontend/searchcar.html', {'rows': rows})

    return render(request, 'frontend/searchcar.html')
