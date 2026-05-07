AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"

MAX_QUALITY = 50
MIN_QUALITY = 0


class GildedRose(object):
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            _wrap(item).update()


def _wrap(item):
    if item.name == SULFURAS:
        return Sulfuras(item)
    elif item.name == AGED_BRIE:
        return AgedBrie(item)
    elif item.name == BACKSTAGE_PASSES:
        return BackstagePasses(item)
    else:
        return NormalItem(item)


class NormalItem:
    def __init__(self, item):
        self.item = item

    def update(self):
        self.item.quality = max(MIN_QUALITY, self.item.quality - 1)
        self.item.sell_in -= 1
        if self.item.sell_in < 0:
            self.item.quality = max(MIN_QUALITY, self.item.quality - 1)


class AgedBrie:
    def __init__(self, item):
        self.item = item

    def update(self):
        self.item.quality = min(MAX_QUALITY, self.item.quality + 1)
        self.item.sell_in -= 1
        if self.item.sell_in < 0:
            self.item.quality = min(MAX_QUALITY, self.item.quality + 1)


class BackstagePasses:
    def __init__(self, item):
        self.item = item

    def update(self):
        if self.item.sell_in < 6:
            self.item.quality = min(MAX_QUALITY, self.item.quality + 3)
        elif self.item.sell_in < 11:
            self.item.quality = min(MAX_QUALITY, self.item.quality + 2)
        else:
            self.item.quality = min(MAX_QUALITY, self.item.quality + 1)
        self.item.sell_in -= 1
        if self.item.sell_in < 0:
            self.item.quality = 0


class Sulfuras:
    def __init__(self, item):
        self.item = item

    def update(self):
        pass


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
