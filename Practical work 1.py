import os

class Book:
    def __init__(self, title, author, status='доступна'):
        self._title = title
        self._author = author
        self._status = status

    def __str__(self):
        return f'{self._title} — {self._author} [{self._status}]'

class Person:
    def __init__(self, name):
        self._name = name

    def run(self, lib):
        pass

class User(Person):
    def __init__(self, name, borrowed=None):
        super().__init__(name)
        self._borrowed = borrowed if borrowed else []

    def borrow(self, book):
        if book._status == 'доступна':
            book._status = 'выдана'
            self._borrowed.append(book)
            return True
        return False

    def return_book(self, book):
        if book in self._borrowed:
            book._status = 'доступна'
            self._borrowed.remove(book)
            return True
        return False

    def run(self, lib):
        while True:
            print(f'\n--- Пользователь: {self._name} ---')
            print('1. Взять книгу\n2. Вернуть книгу\n0. Назад')
            c = input('> ')
            if c == '1':
                avail = [b for b in lib.books if b._status == 'доступна']
                if not avail:
                    print('Нет доступных книг.')
                    continue
                for i, b in enumerate(avail, 1):
                    print(f'{i}. {b}')
                try:
                    n = int(input('Номер: '))
                    b = avail[n-1]
                    if self.borrow(b):
                        print(f'Взяли "{b._title}"')
                        lib.save()
                except:
                    print('Ошибка')
            elif c == '2':
                if not self._borrowed:
                    print('Нет взятых книг.')
                    continue
                for i, b in enumerate(self._borrowed, 1):
                    print(f'{i}. {b}')
                try:
                    n = int(input('Номер: '))
                    b = self._borrowed[n-1]
                    if self.return_book(b):
                        print(f'Вернули "{b._title}"')
                        lib.save()
                except:
                    print('Ошибка')
            elif c == '0':
                break

class Librarian(Person):
    def run(self, lib):
        while True:
            print(f'\n--- Библиотекарь: {self._name} ---')
            print('1. Добавить книгу\n2. Удалить книгу\n3. Зарегистрировать пользователя')
            print('4. Зарегистрировать библиотекаря\n5. Список пользователей\n6. Список книг\n0. Назад')
            c = input('> ')
            if c == '1':
                t = input('Название: ')
                a = input('Автор: ')
                lib.books.append(Book(t, a))
                lib.save()
                print('Книга добавлена')
            elif c == '2':
                t = input('Название: ')
                a = input('Автор: ')
                for b in lib.books:
                    if b._title == t and b._author == a:
                        if b._status == 'выдана':
                            print('Книга выдана, удалить нельзя')
                        else:
                            lib.books.remove(b)
                            lib.save()
                            print('Удалено')
                        break
                else:
                    print('Не найдена')
            elif c == '3':
                n = input('Имя пользователя: ')
                if any(u._name == n for u in lib.users):
                    print('Уже есть')
                else:
                    lib.users.append(User(n))
                    lib.save()
                    print('Пользователь зарегистрирован')
            elif c == '4':
                n = input('Имя библиотекаря: ')
                if any(l._name == n for l in lib.libs):
                    print('Уже есть')
                else:
                    lib.libs.append(Librarian(n))
                    lib.save()
                    print('Библиотекарь зарегистрирован')
            elif c == '5':
                if not lib.users:
                    print('Нет пользователей')
                else:
                    print('\nПользователи:')
                    for u in lib.users:
                        print('-', u._name)
            elif c == '6':
                if not lib.books:
                    print('Нет книг')
                else:
                    print('\nВсе книги:')
                    for b in lib.books:
                        print('-', b)
            elif c == '0':
                break

class Library:
    def __init__(self):
        self.books = []
        self.users = []
        self.libs = []
        self.load()

    def load(self):

        if os.path.exists('books.txt'):
            with open('books.txt', 'r', encoding='utf-8') as f:
                for line in f:
                    t, a, s = line.strip().split('|')
                    self.books.append(Book(t, a, s))
        
        if os.path.exists('users.txt'):
            with open('users.txt', 'r', encoding='utf-8') as f:
                for line in f:
                    parts = line.strip().split('|')
                    name = parts[0]
                    borrowed = []
                    if len(parts) > 1 and parts[1]:
                        for item in parts[1].split(','):
                            if item:
                                tt, aa = item.split(';')
                                for b in self.books:
                                    if b._title == tt and b._author == aa:
                                        borrowed.append(b)
                    self.users.append(User(name, borrowed))
        
        if os.path.exists('librarians.txt'):
            with open('librarians.txt', 'r', encoding='utf-8') as f:
                for line in f:
                    self.libs.append(Librarian(line.strip()))
        else:
            self.libs = [Librarian('admin')]

    def save(self):
        with open('books.txt', 'w', encoding='utf-8') as f:
            for b in self.books:
                f.write(f'{b._title}|{b._author}|{b._status}\n')
        
        with open('users.txt', 'w', encoding='utf-8') as f:
            for u in self.users:
                bk = ','.join(f'{b._title};{b._author}' for b in u._borrowed)
                f.write(f'{u._name}|{bk}\n')
        

        with open('librarians.txt', 'w', encoding='utf-8') as f:
            for l in self.libs:
                f.write(f'{l._name}\n')

lib = Library()

while True:
    print('\n' + '='*30)
    print('         БИБЛИОТЕКА')
    print('='*30)
    print('1. Войти как библиотекарь')
    print('2. Войти как пользователь')
    print('3. Зарегистрировать пользователя')
    print('4. Зарегистрировать библиотекаря')
    print('0. Выход')
    print('='*30)
    r = input('> ')
    
    if r == '1':  
        n = input('Имя библиотекаря: ')
        l = next((l for l in lib.libs if l._name == n), None)
        if l:
            l.run(lib)
        else:
            print('❌ Библиотекарь не найден!')
            print('Хотите зарегистрироваться? (1 - да, 0 - нет)')
            if input('> ') == '1':
                lib.libs.append(Librarian(n))
                lib.save()
                print('✅ Зарегистрированы! Войдите снова.')
    
    elif r == '2': 
        n = input('Имя пользователя: ')
        u = next((u for u in lib.users if u._name == n), None)
        if u:
            u.run(lib)
        else:
            print('❌ Пользователь не найден!')
            print('Хотите зарегистрироваться? (1 - да, 0 - нет)')
            if input('> ') == '1':
                lib.users.append(User(n))
                lib.save()
                print('✅ Зарегистрированы! Войдите снова.')
    
    elif r == '3':  
        n = input('Имя нового пользователя: ')
        if any(u._name == n for u in lib.users):
            print('❌ Уже есть такой пользователь!')
        else:
            lib.users.append(User(n))
            lib.save()
            print(f'✅ Пользователь "{n}" зарегистрирован!')
    
    elif r == '4':  
        n = input('Имя нового библиотекаря: ')
        if any(l._name == n for l in lib.libs):
            print('❌ Уже есть такой библиотекарь!')
        else:
            lib.libs.append(Librarian(n))
            lib.save()
            print(f'✅ Библиотекарь "{n}" зарегистрирован!')
    
    elif r == '0':
        lib.save()
        print('💾 Данные сохранены. До свидания!')
        break