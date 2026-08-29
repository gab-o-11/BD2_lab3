

class registro:
    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre


class pagina:
    def __init__(self, fb):
        self.factor_bloque = fb
        self.bucket = []
        self.puntero = None

    @property
    def ocupado(self):
        return len(self.bucket)

    def add_record(self, new_record):
        if len(self.bucket) < self.factor_bloque:
            self.bucket.append(new_record)
        else:
            if self.puntero is None:
                self.puntero = pagina(self.factor_bloque)
            self.puntero.add_record(new_record)
        print(f"Se añadió el registro con id {new_record.id} correctamente")

    def add_puntero(self, value):
        self.puntero = value


class HashFile:
    def __init__(self, filename, lenght):
        self.filename = filename
        self.lenght = lenght
        self.map: dict[int, pagina] = {}
        for i in range(lenght):
            self.map[i] = pagina(3)

    def hash_fucntion(self, id):
        return id % self.lenght

    def add_record(self, record):
        index = self.hash_fucntion(record.id)
        self.map[index].add_record(record)
        return 1

    def search_record(self, id):
        index = self.hash_fucntion(id)
        page = self.map[index]
        while page is not None:
            for record in page.bucket:
                if record.id == id:
                    return record
            page = page.puntero
        print("no se encontro el registro")
        return None

    def search_record_position(self, id):
        index = self.hash_fucntion(id)
        page = self.map[index]
        while page is not None:
            for pos, record in enumerate(page.bucket):
                if record.id == id:
                    return index, pos
            page = page.puntero
        return None

    def eliminar_registro(self, id):
        result = self.search_record_position(id)
        if result is None:
            print("no se encontro el registro")
            return
        index, pos = result
        self.map[index].bucket.pop(pos)


bd = HashFile("Registro_pro", 4)
registro1 = registro(1, "Gabriel")
registro2 = registro(2, "Heider")
registro3 = registro(10, "Felix")
registro4 = registro(14, "Javier")
registro5 = registro(18, "Rafael")
registro6 = registro(22, "Eric")
bd.add_record(registro1)
bd.add_record(registro2)
bd.add_record(registro3)
bd.add_record(registro4)
bd.add_record(registro5)
bd.add_record(registro6)
