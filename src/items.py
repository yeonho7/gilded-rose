from constants import MIN_QUALITY, MAX_QUALITY


class Item:
    def __init__(self, name, sell_in, quality):
        if not name:
            raise ValueError("name must not be empty")
        if quality < MIN_QUALITY:
            raise ValueError("quality cannot be negative")
        if quality > MAX_QUALITY:
            raise ValueError(f"quality cannot exceed {MAX_QUALITY}")
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def update(self):
        delta = -2 if self.sell_in <= 0 else -1
        self.sell_in -= 1
        self.quality = max(MIN_QUALITY, self.quality + delta)

    def __eq__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return (self.name, self.sell_in, self.quality) == (other.name, other.sell_in, other.quality)

    def __repr__(self):
        return f"{self.name}, {self.sell_in}, {self.quality}"


class AgedBrie(Item):
    def __init__(self, sell_in, quality):
        super().__init__("Aged Brie", sell_in, quality)

    def update(self):
        delta = 2 if self.sell_in <= 0 else 1
        self.sell_in -= 1
        self.quality = min(MAX_QUALITY, self.quality + delta)


class BackstagePasses(Item):
    def __init__(self, sell_in, quality):
        super().__init__("Backstage passes to a TAFKAL80ETC concert", sell_in, quality)

    def update(self):
        if self.sell_in <= 0:
            self.sell_in -= 1
            self.quality = MIN_QUALITY
            return
        delta = 3 if self.sell_in <= 5 else (2 if self.sell_in <= 10 else 1)
        self.sell_in -= 1
        self.quality = min(MAX_QUALITY, self.quality + delta)


class Sulfuras(Item):
    def __init__(self, sell_in, quality):
        if quality < MIN_QUALITY:
            raise ValueError("quality cannot be negative")
        self.name = "Sulfuras, Hand of Ragnaros"
        self.sell_in = sell_in
        self.quality = quality

    def update(self):
        pass
