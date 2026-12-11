import tkinter as tk

#Node

class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None       #kolejny węzeł
        self.previous_node = None   #poprzedni węzeł

#lista jednokierunkowa

class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None   #pierwszy
        self.tail: Node | None = None   #ostatni
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:        #przypadek pustej listy
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head    #nowy węzeł podpięty na początek
            self.head = new_node              #przesunięcie head na początek
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node         #nowy węzeł podpięty na koniec
            self.tail = new_node                   #przesunięcie tail na koniec
        self._size += 1

    def remove_from_beginning(self):
        if self._size == 0:
            return None
        rmvd = self.head.value                 #zapisuje wartość head do nowej zmiennej
        self.head = self.head.next_node        #zmiana head na następny element
        if self.head is None:
            self.tail = None
        self._size -= 1
        return rmvd

    def remove_from_end(self):
        if self.head is None:
            return None
        rmvd = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            c = self.head
            while c.next_node != self.tail:        #wyszukuje element znajdujący się przed tailem
                c = c.next_node
            c.next_node = None
            self.tail = c                         #po znalezieniu ustala nowy tail
        self._size -= 1
        return rmvd

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        c = self.head                                                         #szukamy elementu stojącego przed tym który chcemy usunąć
        while c.next_node is not None and c.next_node.value != value:
            c = c.next_node
        if c.next_node is None:
            return None
        rmvd = c.next_node.value
        if c.next_node == self.tail:                         #zamiana taila jeżeli zostanie usunięty
            self.tail = c
        c.next_node = c.next_node.next_node
        self._size -= 1
        return rmvd

    def find(self, value):
        c = self.head
        while c is not None:                             #zaczyna od początku i przechodzi po całości w prawo aż nie znajdzie szukanej wartości
            if c.value == value:
                return c
            c = c.next_node
        return None

    def to_list(self):                                    #działa podobnie do find() dodając po kolei od lewej wartości do nowej listy
        lista = []
        c = self.head
        while c is not None:
            lista.append(c.value)
            c = c.next_node
        return lista

    def count_elements(self):
        return self._size

#lista dwukierunkowa

class DoublyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head                    #połączenie nowego węzła z headem w obie strony
            self.head.previous_node = new_node
            self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node                     #połączenie taila z nowym węzłem w obie strony
            new_node.previous_node = self.tail
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        rmvd = self.head.value
        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node               #przesunięcie heada na następny element
            self.head.previous_node = None                #odcięcie połączenia starego heada
        self._size -= 1
        return rmvd

    def remove_from_end(self):
        if self.head is None:
            return None
        rmvd = self.tail.value
        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous_node   #przesunięcie taila na poprzedni element
            self.tail.next_node = None            #odcięcie połączenia satrego taila
        self._size -= 1
        return rmvd

    def to_list_reverse(self):
        lista = []
        c = self.tail
        while c is not None:                     #działa jak to_list tylko zamiast od heada zaczyna od taila i wstawia wartości od końca do nowej listy aż do heada
            lista.append(c.value)
            c = c.previous_node
        return lista

    def remove_value(self, value):
        c = self.find(value)
        if c is None:
            return None
        if c == self.head:
            return self.remove_from_beginning()
        elif c == self.tail:
            return self.remove_from_end()
        else:
            c.previous_node.next_node = c.next_node              #węzeł przed c wskazuje na węceł za c
            c.next_node.previous_node = c.previous_node          #węzeł za c wskazuje na węzeł przed c
            self._size -= 1
            return c.value

#cykliczna lista jednokierunkowa

class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node
            self.tail.next_node = self.head  #połączenie tail z nowym headem
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
            self.tail.next_node = self.head   #połączenie nowego taila z headem
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        rmvd = self.head.value
        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node     #następny element staje się headem
            self.tail.next_node = self.head     #tail połączony z nowych headem
        self._size -= 1
        return rmvd

    def remove_from_end(self):
        if self.head is None:
            return None
        rmvd = self.tail.value
        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            c = self.head                           #szukanie nowego taila(element stojący przed starym tailem)
            while c.next_node != self.tail:
                c = c.next_node
            self.tail = c
            self.tail.next_node = self.head         #połączenie nowego taila z headem
        self._size -= 1
        return rmvd

    def find(self, value):
        c = self.head
        for _ in range(self._size):
            if c.value == value:
                return c
            c = c.next_node
        return None

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        c = self.head
        while c.next_node != self.head and c.next_node.value != value:
            c = c.next_node
        if c.next_node == self.head:
            return None
        rmvd = c.next_node.value
        if c.next_node == self.tail:           #jeżeli zostanie usunięty tail uwtawia nowy
            self.tail = c
        c.next_node = c.next_node.next_node    #c wskazuje na element za usuniętym
        self._size -= 1
        return rmvd

    def to_list(self):
        lista = []
        c = self.head
        for _ in range(self._size):
            lista.append(c.value)
            c = c.next_node
        return lista

#cykliczna lista dwukierunkowa

class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
        else:
            self.head.previous_node = new_node   #wpięcie pomiędzy head i tail
            self.tail.next_node = new_node
            new_node.next_node = self.head
            new_node.previous_node = self.tail
            self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
        else:
            self.tail.next_node = new_node
            self.head.previous_node = new_node
            new_node.next_node = self.head
            new_node.previous_node = self.tail
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        rmvd = self.head.value
        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = self.tail   #obustronne połączenie pomiędzy nowym headem i tailem
            self.tail.next_node = self.head
        self._size -= 1
        return rmvd

    def remove_from_end(self):
        if self.head is None:
            return None
        rmvd = self.tail.value
        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous_node   #obustronne połączenie pomiędzy nowym tailem i headem
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        self._size -= 1
        return rmvd

    def remove_value(self, value):
        c = self.find(value)
        if c is None:
            return None
        if c == self.head:
            return self.remove_from_beginning()
        if c == self.tail:
            return self.remove_from_end()

        c.previous_node.next_node = c.next_node
        c.next_node.previous_node = c.previous_node
        self._size -= 1
        return c.value

    def to_list(self):
        lista = []
        c = self.head
        for _ in range(self._size):
            lista.append(c.value)
            c = c.next_node
        return lista

    def to_list_reverse(self):
        lista = []
        c = self.tail
        for _ in range(self._size):
            lista.append(c.value)
            c = c.previous_node
        return lista

    def find(self, value):
        c = self.head
        for _ in range(self._size):
            if c.value == value:
                return c
            c = c.next_node
        return None

#kolejka FIFO

class QueueFIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def enqueue(self, value):
        self._list.add_at_end(value)    #nowy element na koniec

    def dequeue(self):
        return self._list.remove_from_beginning()   #usunięcie elementu z początku

    def peek(self):
        if self._list.head is None:
            return None
        return self._list.head.value               #pokazuje pierwszy element

    def is_empty(self):
        return self._list.count_elements() == 0

    def size(self):
        return self._list.count_elements()

#stos LIFO

class StackLIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def push(self, value):
        self._list.add_at_beginning(value)               #dokłada element na początek

    def pop(self):
        return self._list.remove_from_beginning()        #zdejmuje ekement z początku

    def peek(self):
        if self._list.head is None:
            return None
        return self._list.head.value

    def is_empty(self):
        return self._list.count_elements() == 0

    def size(self):
        return self._list.count_elements()

#aplikacja okienkowa wygenerowana przy użyciu AI

class App:
    # Paleta jasnych szarości
    BG_MAIN = "#F3F4F6"      # Główne tło okna
    BG_PANEL = "#E5E7EB"     # Tło górnego panelu i paska statusu
    BG_CANVAS = "#FAFAFA"    # Tło płótna
    BG_NODE = "#FFFFFF"      # Wypełnienie węzła
    BG_FOUND = "#D1D5DB"     # Wypełnienie znalezionego węzła
    BG_BTN = "#E5E7EB"       # Przycisk domyślny
    BG_BTN_HOVER = "#D1D5DB" # Przycisk po najechaniu
    BORDER = "#9CA3AF"       # Ramki i strzałki
    NODE_BORDER = "#6B7280"  # Obramowanie węzłów
    FOUND_BORDER = "#111827" # Obramowanie znalezionego węzła
    TEXT_DARK = "#1F2937"    # Główny tekst
    TEXT_MUTED = "#4B5563"   # Etykiety pomocnicze

    def __init__(self, root):
        self.root = root
        self.root.title("Struktury danych")
        self.root.configure(bg=self.BG_MAIN, padx=16, pady=16)

        self.classes = {
            "SinglyLinkedList": SinglyLinkedList,
            "DoublyLinkedList": DoublyLinkedList,
            "CircularSinglyLinkedList": CircularSinglyLinkedList,
            "CircularDoublyLinkedList": CircularDoublyLinkedList,
            "QueueFIFO": QueueFIFO,
            "StackLIFO": StackLIFO,
        }

        self.choice = tk.StringVar(value="SinglyLinkedList")
        self.data = SinglyLinkedList()
        self.highlighted_node = None

        # Górny pasek wyboru i wpisywania wartości
        top_frame = tk.Frame(
            root,
            bg=self.BG_PANEL,
            padx=12,
            pady=10,
            highlightbackground=self.BORDER,
            highlightthickness=1,
        )
        top_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(
            top_frame,
            text="Struktura:",
            bg=self.BG_PANEL,
            fg=self.TEXT_DARK,
            font=("Segoe UI", 10, "bold"),
        ).pack(side=tk.LEFT, padx=(0, 6))

        menu = tk.OptionMenu(top_frame, self.choice, *self.classes.keys(), command=self.change_type)
        menu.configure(
            bg=self.BG_NODE,
            fg=self.TEXT_DARK,
            activebackground=self.BG_BTN_HOVER,
            activeforeground=self.TEXT_DARK,
            highlightthickness=0,
            relief=tk.FLAT,
            font=("Segoe UI", 10),
        )
        menu["menu"].configure(
            bg=self.BG_NODE,
            fg=self.TEXT_DARK,
            activebackground=self.BG_BTN_HOVER,
            activeforeground=self.TEXT_DARK,
        )
        menu.pack(side=tk.LEFT, padx=(0, 16))

        tk.Label(
            top_frame,
            text="Wartość:",
            bg=self.BG_PANEL,
            fg=self.TEXT_DARK,
            font=("Segoe UI", 10, "bold"),
        ).pack(side=tk.LEFT, padx=(0, 6))

        self.entry = tk.Entry(
            top_frame,
            width=12,
            bg=self.BG_NODE,
            fg=self.TEXT_DARK,
            insertbackground=self.TEXT_DARK,
            relief=tk.FLAT,
            highlightbackground=self.BORDER,
            highlightthickness=1,
            font=("Segoe UI", 10),
        )
        self.entry.pack(side=tk.LEFT)
        self.entry.bind("<Return>", lambda _: self.default_action())

        # Pasek przycisków operacji
        self.btn_frame = tk.Frame(root, bg=self.BG_MAIN)
        self.btn_frame.pack(fill=tk.X, pady=(0, 10))

        # Płótno wizualizacji
        self.canvas = tk.Canvas(
            root,
            width=820,
            height=190,
            bg=self.BG_CANVAS,
            highlightbackground=self.BORDER,
            highlightthickness=1,
        )
        self.canvas.pack()

        # Pasek statusu
        self.info = tk.Label(
            root,
            text="Gotowy do pracy",
            bg=self.BG_PANEL,
            fg=self.TEXT_DARK,
            anchor="w",
            padx=10,
            pady=6,
            font=("Segoe UI", 10),
            highlightbackground=self.BORDER,
            highlightthickness=1,
        )
        self.info.pack(fill=tk.X, pady=(10, 0))

        self.make_buttons()
        self.draw()

    def default_action(self):
        name = self.choice.get()
        if name == "StackLIFO":
            self.run(self.data.push, True)
        elif name == "QueueFIFO":
            self.run(self.data.enqueue, True)
        else:
            self.run(self.data.add_at_end, True)

    def change_type(self, _):
        self.data = self.classes[self.choice.get()]()
        self.highlighted_node = None
        self.info.config(text=f"Wybrano: {self.choice.get()}")
        self.make_buttons()
        self.draw()

    def get_val(self):
        raw = self.entry.get().strip()
        self.entry.delete(0, tk.END)
        digits = raw[1:] if raw.startswith("-") else raw
        if not digits.isdigit():
            self.info.config(text="Błąd: wpisz liczbę całkowitą")
            return None
        return int(raw)

    def run(self, func, needs_val=False, is_search=False):
        if needs_val:
            val = self.get_val()
            if val is None:
                return
            res = func(val)
        else:
            res = func()

        if is_search:
            self.highlighted_node = res
        else:
            self.highlighted_node = None

        if isinstance(res, Node):
            res = f"Znaleziono ({res.value})"
        elif is_search and res is None:
            res = "Nie znaleziono"

        self.info.config(text=f"Wynik: {res}")
        self.draw()

    def style_button(self, parent, text, cmd):
        btn = tk.Button(
            parent,
            text=text,
            command=cmd,
            bg=self.BG_BTN,
            fg=self.TEXT_DARK,
            activebackground=self.BG_BTN_HOVER,
            activeforeground=self.TEXT_DARK,
            relief=tk.FLAT,
            padx=9,
            pady=5,
            cursor="hand2",
            font=("Segoe UI", 9, "bold"),
            highlightbackground=self.BORDER,
            highlightthickness=1,
        )
        btn.bind("<Enter>", lambda _: btn.config(bg=self.BG_BTN_HOVER))
        btn.bind("<Leave>", lambda _: btn.config(bg=self.BG_BTN))
        return btn

    def make_buttons(self):
        for w in self.btn_frame.winfo_children():
            w.destroy()

        name = self.choice.get()
        if name == "StackLIFO":
            btns = [
                ("Push", lambda: self.run(self.data.push, True)),
                ("Pop", lambda: self.run(self.data.pop)),
                ("Peek", lambda: self.run(self.data.peek)),
                ("To list", lambda: self.run(self.data._list.to_list)),
            ]
        elif name == "QueueFIFO":
            btns = [
                ("Enqueue", lambda: self.run(self.data.enqueue, True)),
                ("Dequeue", lambda: self.run(self.data.dequeue)),
                ("Peek", lambda: self.run(self.data.peek)),
                ("To list", lambda: self.run(self.data._list.to_list)),
            ]
        else:
            btns = [
                ("Dodaj początek", lambda: self.run(self.data.add_at_beginning, True)),
                ("Dodaj koniec", lambda: self.run(self.data.add_at_end, True)),
                ("Usuń początek", lambda: self.run(self.data.remove_from_beginning)),
                ("Usuń koniec", lambda: self.run(self.data.remove_from_end)),
                ("Usuń wartość", lambda: self.run(self.data.remove_value, True)),
                ("Szukaj", lambda: self.run(self.data.find, True, is_search=True)),
                ("To list", lambda: self.run(self.data.to_list)),
            ]
            if isinstance(self.data, DoublyLinkedList):
                btns.append(("To list reverse", lambda: self.run(self.data.to_list_reverse)))

        for text, cmd in btns:
            self.style_button(self.btn_frame, text, cmd).pack(side=tk.LEFT, padx=(0, 5))

    def get_nodes(self, lst):
        nodes = []
        c = lst.head
        for _ in range(lst.count_elements()):
            if c is None:
                break
            nodes.append(c)
            c = c.next_node
        return nodes

    def draw(self):
        self.canvas.delete("all")
        lst = self.data._list if hasattr(self.data, "_list") else self.data
        nodes = self.get_nodes(lst)

        if not nodes:
            self.canvas.create_text(
                410,
                95,
                text="Struktura jest pusta",
                fill=self.TEXT_MUTED,
                font=("Segoe UI", 11, "italic"),
            )
            return

        arrow_type = tk.BOTH if isinstance(lst, DoublyLinkedList) else tk.LAST
        name = self.choice.get()

        for i, node in enumerate(nodes):
            x = 35 + i * 85
            is_found = node is self.highlighted_node

            fill_color = self.BG_FOUND if is_found else self.BG_NODE
            border_color = self.FOUND_BORDER if is_found else self.NODE_BORDER
            border_width = 2.5 if is_found else 1.5

            # Cień węzła
            self.canvas.create_rectangle(x + 2, 62, x + 56, 106, fill="#E5E7EB", outline="")
            # Główny prostokąt węzła
            self.canvas.create_rectangle(
                x, 60, x + 54, 104, fill=fill_color, outline=border_color, width=border_width
            )
            # Wartość w środku
            self.canvas.create_text(
                x + 27, 82, text=str(node.value), fill=self.TEXT_DARK, font=("Segoe UI", 10, "bold")
            )

            # Etykiety krańców struktury
            if i == 0:
                label = "TOP" if name == "StackLIFO" else ("FRONT" if name == "QueueFIFO" else "HEAD")
                self.canvas.create_text(
                    x + 27, 45, text=label, fill=self.TEXT_MUTED, font=("Segoe UI", 8, "bold")
                )
            if i == len(nodes) - 1 and name != "StackLIFO":
                label = "REAR" if name == "QueueFIFO" else "TAIL"
                y_offset = 32 if len(nodes) == 1 else 45
                self.canvas.create_text(
                    x + 27, y_offset, text=label, fill=self.TEXT_MUTED, font=("Segoe UI", 8, "bold")
                )

            # Strzałki między węzłami
            if i < len(nodes) - 1:
                self.canvas.create_line(
                    x + 54,
                    82,
                    x + 85,
                    82,
                    arrow=arrow_type,
                    fill=self.NODE_BORDER,
                    width=1.5,
                )

        # Strzałka powrotna dla list cyklicznych
        if isinstance(lst, (CircularSinglyLinkedList, CircularDoublyLinkedList)):
            last_x = 35 + (len(nodes) - 1) * 85 + 27
            first_x = 35 + 27
            self.canvas.create_line(
                last_x,
                104,
                last_x,
                140,
                first_x,
                140,
                first_x,
                104,
                arrow=arrow_type,
                fill=self.NODE_BORDER,
                width=1.5,
                dash=(4, 2),
            )

#testowanie działania

def test_list_cases(cls):
    print(f"\n=== {cls.__name__} ===")
    lst = cls()

    # 1. test pustej struktury
    r1 = lst.remove_from_beginning()
    r2 = lst.remove_from_end()
    r3 = lst.remove_value(7)
    r4 = lst.find(7)
    assert r1 is None and r2 is None and r3 is None and r4 is None
    print(f"1. {r1}, {r2}, {r3}, {r4}")

    # 2. test jednego węzła
    lst.add_at_beginning(7)
    assert lst.remove_from_beginning() == 7
    assert lst.head is None and lst.tail is None

    lst.add_at_end(7)
    assert lst.remove_from_end() == 7
    assert lst.head is None and lst.tail is None
    print(f"2. Jeden węzeł: head: {lst.head}, tail: {lst.tail}, size: {lst._size}")

    # 3. test kilka elementów
    for x in [2, 7, 10]:
        lst.add_at_end(x)
    assert lst.to_list() == [2, 7, 10]
    print(f"3. {lst.to_list()}")

    # 4. test cykle
    found_23 = lst.find(23)
    assert found_23 is None
    assert lst.to_list() == [2, 7, 10]
    print(f"4. Cykle: find(23): {found_23}, lista: {lst.to_list()}")

    # 5. test duplikaty
    dup = cls()
    for x in [7, 6, 7, 3]:
        dup.add_at_end(x)
    first_node = dup.head
    assert dup.find(7) is first_node
    assert dup.remove_value(7) == 7
    assert dup.head is not first_node
    assert dup.to_list() == [6, 7, 3]
    print(f"5. Duplikaty [7, 6, 7, 3] -> po usunięciu: {dup.to_list()}")


def run_tests():
    for cls in [
        SinglyLinkedList,
        DoublyLinkedList,
        CircularSinglyLinkedList,
        CircularDoublyLinkedList,
    ]:
        test_list_cases(cls)

    # 6. test pobierania
    print("\n=== QueueFIFO ===")
    q = QueueFIFO()
    for x in [7, 10, 2]:
        q.enqueue(x)
    q_res = [q.dequeue() for _ in range(4)]
    assert q_res == [7, 10, 2, None]                  #test czy program podaje wartość oczekiwaną(poprawną)
    print(f"6. Kolejka FIFO (4 pobrania): {q_res}")

    # 7. test pobierania
    print("\n=== StackLIFO ===")
    s = StackLIFO()
    for x in [7, 10, 2]:
        s.push(x)
    s_res = [s.pop() for _ in range(4)]
    assert s_res == [2, 10, 7, None]                   #test czy program podaje wartość oczekiwaną(poprawną)
    print(f"7. Stos LIFO (4 pobrania): {s_res}")

    # 8. błąd gui
    print("\n=== Test GUI ===")
    root = tk.Tk()
    app = App(root)
    app.data.add_at_end(7)
    app.entry.insert(0, "abc")
    app.run(app.data.add_at_end, needs_val=True)
    assert app.info.cget("text") == "Błąd: wpisz liczbę całkowitą"
    assert app.data.to_list() == [7]
    root.destroy()



def main():
    run_tests()
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()