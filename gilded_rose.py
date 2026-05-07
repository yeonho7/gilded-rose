from items import Item, AgedBrie, BackstagePasses, Sulfuras


class GildedRose:
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            item.update()
