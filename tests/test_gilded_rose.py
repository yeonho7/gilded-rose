from items import Item, AgedBrie, BackstagePasses, Sulfuras
from gilded_rose import GildedRose


class TestGildedRose:
    def test_update_quality_calls_update_on_all_items(self):
        items = [Item("a", 5, 10), AgedBrie(5, 10)]
        GildedRose(items).update_quality()
        assert items[0].quality == 9
        assert items[1].quality == 11

    def test_empty_list_does_not_raise(self):
        GildedRose([]).update_quality()

    def test_all_item_types_updated_in_one_pass(self):
        normal = Item("Normal", 5, 10)
        brie = AgedBrie(5, 10)
        passes = BackstagePasses(15, 10)
        sulfuras = Sulfuras(5, 80)
        GildedRose([normal, brie, passes, sulfuras]).update_quality()
        assert normal.quality == 9
        assert brie.quality == 11
        assert passes.quality == 11
        assert sulfuras.quality == 80

    def test_multiple_days_simulation(self):
        # 콘서트가 3일 후인 패스: +3씩 증가 후 콘서트 당일에 0
        passes = BackstagePasses(3, 30)
        gr = GildedRose([passes])
        gr.update_quality()  # sell_in=2, quality=33
        gr.update_quality()  # sell_in=1, quality=36
        gr.update_quality()  # sell_in=0, quality=39
        gr.update_quality()  # sell_in=-1, quality=0 (콘서트 종료)
        assert passes.sell_in == -1
        assert passes.quality == 0
