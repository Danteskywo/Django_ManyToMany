from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseRedirect
from .models import Course, Student, Enrollment
from datetime import date


# Create your views here.
def index(request):
    # # students = Student.objects.all()
    # # python = Course.objects.create(name="Python")

    # # ilya = Student.objects.create(name="Ilya")
    # # robert = Student.objects.create(name="Robert")

    # # ilya_python = Enrollment(student = ilya, course=python,
    # #                           date=date.today(), mark=5)
    # # robert_python = Enrollment(student = robert, course= python,
    # #                             date=date.today(), mark=4)
    
    # # ilya_python.save()
    # # robert_python.save()

    # # ilya_python = ilya.courses.all()
    # # print(ilya_python[0].name)      #

    # # python_students = python.student_set.all()
    # # print(python_students[0].name)   #

    # django = Course.objects.create(name="Django")
    # python = Course.objects.create(name="Python")
    # java = Course.objects.create(name="Java")

    # masha = Student.objects.create(name="Masha")

    # masha.courses.add(django, through_defaults={"date":date.today(), "mark":5})
    # masha.courses.create(name="C++", through_defaults={"date":date.today(), "mark":4})

    # print(masha.courses.all().values_list())

    # masha.courses.set([python, java], through_defaults={"date":date.today(), "mark":3})
    # print(masha.courses.all().values_list())

    # marta = Student.objects.create(name="Marta")

    # marta.courses.set([python,django, java], through_defaults={"date":date.today(),"mark":5})
    # print(marta.courses.all().values_list())

    # # marta.courses.remove(django)
    # # print(marta.courses.all().values_list())

    # # marta.courses.clear()
    # # print(marta.courses.all().values_list())

    # students = Student.objects.filter(
    #     courses__name = "Python",
    #     enrollment__mark = 4
    # )
    # print(students.values_list())

    students = Student.objects.all()
    
    return render (request, "index.html",{"students":students})


def create(request):
    initialize()
    if request.method == "POST":
        student = Student()
        student.name = request.POST.get("name")
        course_ids = request.POST.getlist("courses")
        student.save()

        courses = Course.objects.filter(id__in=course_ids)
        student.courses.set(courses, through_defaults={"date":date.today(), "mark":0})
        return HttpResponseRedirect("/")
    courses = Course.objects.all()
    return render(request, "create.html", {"courses":courses})

def initialize():
    # Student.objects.all().delete()
    # Courses.objects.all().delete()
    if Course.objects.all().count() == 0:
        Course.objects.create(name = "Python")
        Course.objects.create(name="Django")
        Course.objects.create(name="FastAPI")
        Course.objects.create(name="С++")

#############################################
                #Теория! 
                # ЗАДАНИЕ№1
# Суть связь многие к многим. Когда один класс не разрывно
# связан с несколькоми классами. При изменениее основного 
# класса меняются 
# два ругих зависимых класса.
# Пример1: Запись к врачу. Класс больной и кабинет приема.
# тогда класс врача и пациента, а кабинет будет промежуточным
#  классом.
# 
# Пример2: Работяги, виды работ, объект строительства.
# объект строительства будет промежуточным, тогда класс
#  бригад
# и класс вида работ будут основными.
# 
# Синтаксис. Какое поле Django  используется для создания 
# связи
#многие ко многим. В модель какого класса первой или второй
#  его принято
# добавлять и почему? Ответ: Тип поля ManyToManyField.
#Удобнее и правильней добавлять в тот класс который больше
#  ведет учет связей.
#Модель в которую добавляеться ManyToManyField, становиться
#  точкой входа

# база даннх: Что автоматически создает Django в базе данных
#  при определении поля ManyToManyField? Как называется эта таблица 
# и какие колонки она обычно содержит?
# Ответ: Django автоматически создает промежуточную таблицу
#(таблица связей) Создаеться имя поля и id. 


                      # ЗАДАНИЕ№2

#Операции с отношениями (Без промежуточной модели)
# Product (name)
# Store (name, products= models.ManyToManyField(Product))

# bread = Product.objects.create(name="Хлеб")
# product_store = Store.objects.get(name="Продуктовый")
# product_store.product.add(bread)

# milk = Product.object.get(name="Молоко")
# store_milk = Store.object.filter(product= milk)


# cheese = Product.objects.get(name="Сыр")
# store_cheese = Store.objects.filter(product=cheese)

# supermarket.objects.get(name="Супермаркет")
# supermarket.products.clear()

# chocolate = Products.objects.get(name="Шоколад")
# for store in Store.objects.filter(product=chocolate):
#     store.products.remove(chocolate)


                    # ЗАДАНИЕ№3
# 1.Причина. Зачем может понадобиться создавать явную 
# промежуточную модель (с аргументом through)?
# Какая основная ограниченность стандартной реализации
# ManyToManyField решается этим подходом?
# Ответ: Промежуточная модель необхадима когда:
# Требуется хранить дополнительные данные, связанные с связью 
# между моделями.
# -Нужно управлять связью более явно, добавлять логику,
# методы и ограничения.
# - Возникает необходимость в атрибутах на связи, которых не
# предусмотрено стандартным ManyToManyField

# # 2.Синтаксис. Какой параметр нужно передать в ManyToManyField,
# чтобы указать на кастомную промежуточную модель? 
# -through 
# class Membership(models.Model):
#     person = models.ForeignKey(Person, on_delete=models.CASCADE)
#     group = models.ForeignKey(Group, on_delete=models.CASCADE)
#     date_joined = models.DateField()
#     invite_reason = models.CharField(max_length=255)

# class Person(models.Model):
#     name = models.CharField(max_length=100)
#     groups = models.ManyToManyField('Group', through='Membership')

# class Group(models.Model):
#     name = models.CharField(max_length=100)
#     Здесь параметр `through='Membership'` указывает,
#     что связь между `Person` и `Group` — это таблица
#     `Membership`, содержащая дополнительные поля.

# 3. Структура. Какой тип связи (ManyToManyField, ForeignKey,
#  OneToOneField)
# должен быть объявлен в промежуточной модели для связи с
#  двумя основными моделями? 
# class Membership(models.Model):
#     person = models.ForeignKey(Person, on_delete=models.CASCADE)
#     group = models.ForeignKey(Group, on_delete=models.CASCADE)
#  один к основной модели, которая выступает в роли
# "отправителя" связи.
# - другой к второй основной модели, которая выступает в
# роли "получателя" связи.

# Такой подход обеспечивает "двунапрвленный" отношение
# many-to-many, заключенное через модель с двумя внешними
# ключами. В случае, например, связи между `Person` и `Group`,
# в промежуточной модели:



