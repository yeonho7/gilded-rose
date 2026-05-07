from constants import MAX_QUALITY, MIN_QUALITY


class Item:
    def __init__(self, name, sell_in, quality):
        if not name:
            raise ValueError("name must not be empty")
        if quality < MIN_QUALITY:
            raise ValueError(f"quality cannot be negative, got {quality}")
        if quality > MAX_QUALITY:
            raise ValueError(f"quality cannot exceed {MAX_QUALITY}, got {quality}")
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def update(self):
        self.quality = max(MIN_QUALITY, self.quality - 1)
        self.sell_in -= 1
        if self.sell_in < 0:
            self.quality = max(MIN_QUALITY, self.quality - 1)

    def __eq__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return self.name == other.name and self.sell_in == other.sell_in and self.quality == other.quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class AgedBrie(Item):
    def __init__(self, sell_in, quality):
        super().__init__("Aged Brie", sell_in, quality)

    def update(self):
        self.quality = min(MAX_QUALITY, self.quality + 1)
        self.sell_in -= 1
        if self.sell_in < 0:
            self.quality = min(MAX_QUALITY, self.quality + 1)


class BackstagePasses(Item):
    def __init__(self, sell_in, quality):
        super().__init__("Backstage passes to a TAFKAL80ETC concert", sell_in, quality)

    def update(self):
        if self.sell_in < 6:
            self.quality = min(MAX_QUALITY, self.quality + 3)
        elif self.sell_in < 11:
            self.quality = min(MAX_QUALITY, self.quality + 2)
        else:
            self.quality = min(MAX_QUALITY, self.quality + 1)
        self.sell_in -= 1
        if self.sell_in < 0:
            self.quality = 0


class Sulfuras(Item):
    def __init__(self, sell_in, quality):
        if quality < MIN_QUALITY:
            raise ValueError(f"quality cannot be negative, got {quality}")
        # bypass Item's MAX_QUALITY check — Sulfuras legitimately holds quality 80
        self.name = "Sulfuras, Hand of Ragnaros"
        self.sell_in = sell_in
        self.quality = quality

    def update(self):
        pass
