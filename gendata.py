import os
import csv
#import time
#import asyncio
#import aiofiles
#from threading import Thread
#from aiocsv import AsyncWriter
from string import ascii_uppercase
from numpy.random import randint
from wonderwords import RandomWord


r = RandomWord()

color_table = [
    "Red",
    "Green",
    "Blue",
    "White",

    "Cyan",
    "Magenta",
    "Yellow",
    "Black",

    "Gold",
    "Silver",
    "Bronze"
]


def gen_category() -> list:
    cat_no = randint(1, 3)
    category = []

    while cat_no > 0:
        new_cat = randint(0, 20)
        if new_cat not in category:
            category.append(new_cat)
            cat_no -= 1

    return category


def gen_characteristic() -> list:
    cha_no = randint(1, 10)
    characteristic = []

    while cha_no > 0:
        new_cha = randint(0, 50)
        if new_cha not in characteristic:
            characteristic.append(new_cha)
            cat_no -= 1

    return characteristic


def gen_plate() -> str:
    return f"{ascii_uppercase[randint(0,26)]}{ascii_uppercase[randint(0,26)]}{ascii_uppercase[randint(0,26)]}{randint(0, 10)}{ascii_uppercase[randint(0,26)]}{randint(1000,10000)}"



class Car():
    def __init__(self, id) -> None:
        self.id_veiculo = id
        self.model = randint(1, 501)
        self.license_plate = f"{ascii_uppercase[randint(0,26)]}{ascii_uppercase[randint(0,26)]}{ascii_uppercase[randint(0,26)]}{randint(0, 10)}{ascii_uppercase[randint(0,26)]}{randint(1000,10000)}"
        self.year_offset = randint(0, 16)
        self.km_per_year = randint(10000, 50001)
        self.color = ["Red","Green","Blue","White","Cyan","Magenta","Yellow","Black","Gold","Silver","Bronze"][randint(0,11)]
        self.available = True
        self.combustivel = ['Gasolina','Diesel','Alcool','Eletrico'][randint(0,4)]
        
    pass


class Client():
    def __init__(self, id) -> None:
        self.id_cliente = id
        self.nome = f"{r.word()} {r.word()}{r.word()}"
        self.cpf = f"{randint(100, 999)}.{randint(100, 999)}.{randint(100, 999)}-{randint(10, 99)}"
        self.cnpj = f"{randint(100, 999)}.{randint(100, 999)}.{randint(100, 999)}.{randint(10, 99)}/{randint(1000, 9999)}-{randint(10, 99)}"
        self.email = f"{r.word()}{r.word()}{randint(0000, 9999)}@gmail.com"
        self.telefone = f"+55 {randint(11, 99)} 9{randint(9100, 9999)}-{randint(1000, 9999)}"
    pass


def gen_vehicle_row(id) -> list:
    car = Car(id)
    return [id, car.model, car.year_offset, car.license_plate, car.color, None, car.combustivel, car.available]


def gen_client_row(id) -> list:
    clt = Client(id)
    return [id, clt.nome, clt.cpf, clt.cnpj, clt.email, clt.telefone]


def count_csv_rows(filename, has_header=True):
    with open(filename, 'r', newline='') as file:
        reader = csv.reader(file)
        row_count = sum(1 for row in reader)
        if has_header:
            return row_count - 1  # Subtract 1 for the header row
        else:
            return row_count


def check_size(file:str) -> int: # Returns size in MB
    return os.path.getsize(file)//1000000


def gen_vehicle_csv(target_size, inst):
    vehicle_path = f"vehicle_{inst}.csv"
    if(os.path.exists(vehicle_path)):
        id = count_csv_rows(vehicle_path)
    else:
        id = 0

    og_id = id

    with open(vehicle_path, 'a', newline='') as file:
        writer = csv.writer(file)

        for id in range(target_size):
            new_line = gen_vehicle_row(id+og_id)
            writer.writerow(new_line)
            print(f"{inst} - Generated Vehicle Row: {id+og_id}")

    print(f"{inst} - Finished Generation")


def gen_client_csv(target_size, inst):
    client_path = f"client_{inst}.csv"
    if(os.path.exists(client_path)):
        id = count_csv_rows(client_path, False)
    else:
        id = 0

    og_id = id

    with open(client_path, 'a', newline='') as file:
        writer = csv.writer(file)

        for id in range(target_size):
            new_line = gen_client_row(id+og_id)
            writer.writerow(new_line)
            print(f"{inst} - Generated Client Row: {id+og_id}")

        print(f"{inst} - Finished Generation")

print("Vehicle Rows to Generate")
vehicle_rows = input()
print("Client Rows to Generate")
client_rows = input()

gen_vehicle_csv(vehicle_rows, 1)
gen_client_csv(client_rows, 1)