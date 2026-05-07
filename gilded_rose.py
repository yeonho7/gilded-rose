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
            if item.name == SULFURAS:
                _update_sulfuras(item)
            elif item.name == AGED_BRIE:
                _update_aged_brie(item)
            elif item.name == BACKSTAGE_PASSES:
                _update_backstage_passes(item)
            else:
                _update_normal(item)


def _update_normal(item):
    item.quality = max(MIN_QUALITY, item.quality - 1)
    item.sell_in -= 1
    if item.sell_in < 0:
        item.quality = max(MIN_QUALITY, item.quality - 1)


def _update_aged_brie(item):
    item.quality = min(MAX_QUALITY, item.quality + 1)
    item.sell_in -= 1
    if item.sell_in < 0:
        item.quality = min(MAX_QUALITY, item.quality + 1)


def _update_backstage_passes(item):
    if item.sell_in < 6:
        item.quality = min(MAX_QUALITY, item.quality + 3)
    elif item.sell_in < 11:
        item.quality = min(MAX_QUALITY, item.quality + 2)
    else:
        item.quality = min(MAX_QUALITY, item.quality + 1)
    item.sell_in -= 1
    if item.sell_in < 0:
        item.quality = 0


def _update_sulfuras(item):
    pass


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
