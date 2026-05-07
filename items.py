MAX_QUALITY = 50
MIN_QUALITY = 0


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def update(self):
        self.quality = max(MIN_QUALITY, self.quality - 1)
        self.sell_in -= 1
        if self.sell_in < 0:
            self.quality = max(MIN_QUALITY, self.quality - 1)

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
        super().__init__("Sulfuras, Hand of Ragnaros", sell_in, quality)

    def update(self):
        pass
