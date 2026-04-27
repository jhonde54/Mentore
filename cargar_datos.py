import os
import sys
import django
import random
from decimal import Decimal
from datetime import date, timedelta

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mentore.settings')
django.setup()

from students.models import Student, Classroom
from grades.models import Grade
from django.contrib.auth.models import User

# ── Configuración ──────────────────────────────────────────────
CLASSROOM_ID = 1
TEACHER_ID   = 2
# ───────────────────────────────────────────────────────────────

classroom = Classroom.objects.get(id=CLASSROOM_ID)
teacher   = User.objects.get(id=TEACHER_ID)

estudiantes = [
    ("Juan Esteban",       "Acosta Riascos",      "M"),
    ("Juan Sebastian",     "Angulo Obando",        "M"),
    ("Gabriela",           "Arango Avendaño",      "F"),
    ("Sofia",              "Arboleda Delgado",     "F"),
    ("Alejandro",          "Atehortua Sanchez",    "M"),
    ("Juan Jose",          "Barandica Sandoval",   "M"),
    ("Catalina",           "Bonilla Ortiz",        "F"),
    ("Daniel",             "Caro Martinez",        "M"),
    ("Gabriela",           "Carrillo Barrera",     "F"),
    ("Ana Maria",          "Castrillon Aguirre",   "F"),
    ("Laura Sofia",        "Cifuentes Obando",     "F"),
    ("Nicolas",            "Correa Galeano",       "M"),
    ("Valentina",          "Delgado Perafan",      "F"),
    ("Sebastian",          "Galarza Tovar",        "M"),
    ("Carlos Andres",      "Garcia Diaz",          "M"),
    ("Violeta",            "Garcia Diaz",          "F"),
    ("Mariana",            "Giraldo Herrera",      "F"),
    ("Maria Guadalupe",    "Giraldo Parra",        "F"),
    ("Javier Alejandro",   "Gomez Leal",           "M"),
    ("Maria Jose",         "Guerrero Pereira",     "F"),
    ("Mariana",            "Guzman Castro",        "F"),
    ("Jhon Deyvid",        "Mahecha Cala",         "M"),
    ("Santiago",           "Mamian Sanchez",       "M"),
    ("Isabella",           "Moreno Vasquez",       "F"),
    ("Emmanuel",           "Ocampo Ocampo",        "M"),
    ("Nicolas",            "Ortiz Espitia",        "M"),
    ("Valeria",            "Perdomo Clavijo",      "F"),
    ("Sara",               "Quiñones Galindo",     "F"),
    ("Juan David",         "Quintero Rivera",      "M"),
    ("Sabina Alexandra",   "Ramirez Trujillo",     "F"),
    ("Mariana",            "Restrepo Garcia",      "F"),
    ("Sebastian",          "Trejos Cobo",          "M"),
    ("Miguel Angel",       "Urbano Nuñez",         "M"),
    ("Sofia",              "Valencia Cardona",     "F"),
    ("Hannah Daniela",     "Viafara Cañadas",      "F"),
]

actividades = [
    ("Taller 1",     "taller",  Decimal("5.0"), "Periodo 1"),
    ("Quiz 1",       "quiz",    Decimal("5.0"), "Periodo 1"),
    ("Parcial 1",    "parcial", Decimal("5.0"), "Periodo 1"),
    ("Taller 2",     "taller",  Decimal("5.0"), "Periodo 2"),
    ("Examen Final", "examen",  Decimal("5.0"), "Periodo 2"),
]

def nota_aleatoria():
    valor = random.randint(35, 50) / 10
    return Decimal(str(valor))

print("Cargando estudiantes y notas del 11A...\n")

creados    = 0
ya_existen = 0

for first_name, last_name, gender in estudiantes:
    if Student.objects.filter(first_name=first_name, last_name=last_name, classroom=classroom).exists():
        print(f"  Ya existe: {first_name} {last_name}")
        ya_existen += 1
        continue

    student = Student.objects.create(
        first_name   = first_name,
        last_name    = last_name,
        document_id  = str(random.randint(1000000000, 1099999999)),
        email        = "",
        parent_email = "",
        parent_name  = "",
        parent_phone = "",
        gender       = gender,
        notes        = "",
        active       = True,
        classroom    = classroom,
        teacher      = teacher,
    )

    for act_name, grade_type, max_score, period in actividades:
        Grade.objects.create(
            activity_name = act_name,
            grade_type    = grade_type,
            score         = nota_aleatoria(),
            max_score     = max_score,
            period        = period,
            date          = date.today() - timedelta(days=random.randint(0, 60)),
            observations  = "",
            student       = student,
        )

    print(f"  ✓ {first_name} {last_name}")
    creados += 1

print(f"\nListo. {creados} estudiantes creados, {ya_existen} ya existían.")
