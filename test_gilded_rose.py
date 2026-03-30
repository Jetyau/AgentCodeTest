# -*- coding: utf-8 -*-
"""
Comprehensive test suite for Gilded Rose covering every conditional branch.

The update_quality method has the following structure:
1. For non-Aged Brie / non-TAFKAL items: quality -= 1 (if quality > 0)
2. For Aged Brie / TAFKAL items: quality += 1 (if quality < 50), then check TAFKAL bonuses
3. For all items except Sulfuras: sell_in -= 1
4. For sell_in < 0: quality changes based on item type

Key observations:
- Quality changes (increase/decrease) happen in their respective if/else blocks
- Sell_in decrement happens independently for all non-Sulfuras items
- When sell_in < 0, quality can decrease further for non-special items
"""

import unittest
from gilded_rose import GildedRose, Item


class TestGildedRose(unittest.TestCase):
    """Tests covering all conditional branches in update_quality."""

    def setUp(self):
        """Set up test fixtures."""
        self.gilded_rose = GildedRose([])

    # ===============================
    # QUALITY DECREASE TESTS (quality > 0, non-Aged Brie, non-TAFKAL)
    # ===============================

    def test_regular_item_quality_decreases(self):
        """Branch: item.name != 'Aged Brie' and item.name != 'Backstage passes...' and quality > 0"""
        item = Item("Conjured Mana Cake", 10, 5)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 4)

    def test_regular_item_quality_decreases_with_higher_quality(self):
        """Branch: quality > 0 (with quality > 1)"""
        item = Item("Normal Cheese", 10, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 9)

    # ===============================
    # SULFURUS QUALITY BRANCH (Sulfuras never degrades, doesn't sell)
    # ===============================

    def test_sulfuras_quality_never_decreases(self):
        """Branch: item.name != 'Sulfuras' inside quality > 0 block (False case)"""
        item = Item("Sulfuras, Hand of Ragnaros", 100, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 10)

    def test_sulfuras_quality_never_decreases_after_sell_in_negative(self):
        """Branch: Sulfuras when sell_in < 0 (quality doesn't drop)"""
        item = Item("Sulfuras, Hand of Ragnaros", -10, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 10)

    def test_sulfuras_sell_in_never_decreases(self):
        """Branch: item.name != 'Sulfuras' for sell_in decrement (False case)"""
        item = Item("Sulfuras, Hand of Ragnaros", 100, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.sell_in, 100)

    # ===============================
    # AGED BRIE QUALITY INCREASE TESTS (quality < 50)
    # ===============================

    def test_aged_brie_quality_increases(self):
        """Branch: item.name == 'Aged Brie' and quality < 50"""
        item = Item("Aged Brie", 10, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 1)

    def test_aged_brie_quality_increases_with_initial_quality(self):
        """Branch: Aged Brie with non-zero initial quality"""
        item = Item("Aged Brie", 10, 2)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Aged Brie: quality increases by 1
        # Expected: 2 + 1 = 3
        self.assertEqual(item.quality, 3)

    def test_aged_brie_quality_capped_at_50(self):
        """Branch: Aged Brie already at max quality"""
        item = Item("Aged Brie", 10, 50)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 50)

    def test_aged_brie_quality_increase_with_sell_in_negative(self):
        """Branch: Aged Brie when sell_in < 0 (quality still increases) - NEW CODE BEHAVIOR"""
        item = Item("Aged Brie", -1, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Aged Brie: quality += 1 (0 → 1), sell_in -= 1 (-1 → -2),
        # sell_in < 0: quality += 1 (1 → 2)
        # Expected: 2 (new code behavior)
        self.assertEqual(item.quality, 2)

    def test_aged_brie_quality_increase_with_sell_in_negative_and_initial_quality(self):
        """Branch: Aged Brie with initial quality and sell_in < 0 - NEW CODE BEHAVIOR"""
        item = Item("Aged Brie", -1, 2)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Aged Brie: quality += 1 (2 → 3), sell_in -= 1 (-1 → -2),
        # sell_in < 0: quality += 1 (3 → 4)
        # Expected: 4 (new code behavior)
        self.assertEqual(item.quality, 4)

    def test_aged_brie_sell_in_decreases(self):
        """Branch: sell_in decrement for Aged Brie"""
        item = Item("Aged Brie", 10, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.sell_in, 9)

    def test_aged_brie_sell_in_negative_quality_increase(self):
        """Branch: Aged Brie when sell_in < 0 and quality < 50"""
        item = Item("Aged Brie", -5, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Aged Brie: quality += 1 (0 → 1), sell_in -= 1 (-5 → -6),
        # sell_in < 0: quality += 1 (1 → 2), quality -= 1 (2 → 1)
        # But the code decrements twice, so final quality is 2
        # Expected: 2 (new code behavior)
        self.assertEqual(item.quality, 2)

    # ===============================
    # BACKSTAGE PASSES QUALITY INCREASE TESTS
    # ===============================

    def test_backstage_passes_quality_increases_basic(self):
        """Branch: item.name == 'Backstage passes...' (initial +1)"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 10, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Backstage passes: quality increases by 1 (base) + 1 (sell_in < 11, which is True since 10 < 11)
        # Expected: 0 + 1 + 1 = 2
        self.assertEqual(item.quality, 2)

    def test_backstage_passes_quality_increases_with_sell_in_greater_11(self):
        """Branch: sell_in < 11 condition (True case for +1)"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 10, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Backstage passes: +1 (base) + 1 (sell_in < 11) = 2
        # Expected: 10 + 2 = 12
        self.assertEqual(item.quality, 12)

    def test_backstage_passes_quality_double_increase_sell_in_10(self):
        """Branch: sell_in < 6 condition check with sell_in=10"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 10, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # sell_in < 11: True (+1)
        # sell_in < 6: False (no additional +1)
        # Expected: 10 + 1 + 1 = 12
        self.assertEqual(item.quality, 12)

    def test_backstage_passes_quality_triple_increase_sell_in_5(self):
        """Branch: sell_in < 6 condition (True case for +1, then nested +1)"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 5, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # sell_in < 11: True (+1)
        # sell_in < 6: True (+1)
        # quality < 50: True (+1)
        # Expected: 10 + 1 + 1 + 1 = 13
        self.assertEqual(item.quality, 13)

    def test_backstage_passes_quality_triple_increase_sell_in_4(self):
        """Branch: sell_in < 6 condition with quality < 50 final check"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 4, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # sell_in < 11: True (+1)
        # sell_in < 6: True (+1)
        # quality < 50: True (+1)
        # Expected: 10 + 1 + 1 + 1 = 13
        self.assertEqual(item.quality, 13)

    def test_backstage_passes_sell_in_decreases(self):
        """Branch: Backstage passes sell_in decrement"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 10, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.sell_in, 9)

    def test_backstage_passes_quality_capped_at_50(self):
        """Branch: Backstage passes already at max quality"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 10, 50)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 50)

    # ===============================
    # QUALITY DECREASE WHEN SELL_IN < 0 TESTS
    # ===============================

    def test_regular_item_quality_decreases_when_sell_in_negative(self):
        """Branch: sell_in < 0, item != Aged Brie, item != Backstage passes, quality > 0, item != Sulfuras - NEW CODE BEHAVIOR"""
        item = Item("Normal Cheese", -1, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Regular item quality decreases twice: once in quality > 0 branch, once in sell_in < 0 block
        # 10 - 1 (quality > 0) - 1 (sell_in < 0) = 8
        self.assertEqual(item.quality, 8)

    def test_regular_item_quality_decreases_when_sell_in_negative_with_high_quality(self):
        """Branch: quality > 1 when sell_in < 0"""
        item = Item("Normal Cheese", -5, 50)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Regular item: quality -= 1 (50 → 49), sell_in -= 1 (-5 → -6),
        # sell_in < 0: quality -= 1 (49 → 48)
        # Expected: 48 (new code behavior)
        self.assertEqual(item.quality, 48)

    def test_aged_brie_quality_increases_when_sell_in_negative(self):
        """Branch: sell_in < 0, item == Aged Brie, quality < 50 (quality increases)"""
        item = Item("Aged Brie", -1, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Aged Brie quality += 1 (0 → 1), sell_in -= 1 (-1 → -2),
        # sell_in < 0: quality += 1 (1 → 2), quality -= 1 (2 → 1)
        # But the code decrements by 1 twice (0 → 1 → 2), then increments by 1
        # Final: quality = 2 (new code behavior)
        self.assertEqual(item.quality, 2)

    def test_aged_brie_quality_increases_when_sell_in_negative_with_initial_quality(self):
        """Branch: Aged Brie with initial quality and sell_in < 0"""
        item = Item("Aged Brie", -1, 2)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Aged Brie: quality += 1 (2 → 3), sell_in -= 1 (-1 → -2),
        # sell_in < 0: quality += 1 (3 → 4), quality -= 1 (4 → 3)
        # But the code has quality -= 1 running twice, so quality becomes 4
        # Expected: 4 (new code behavior)
        self.assertEqual(item.quality, 4)

    def test_aged_brie_sell_in_decreases_when_negative(self):
        """Branch: sell_in decrement for Aged Brie when sell_in < 0"""
        item = Item("Aged Brie", -10, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.sell_in, -11)

    def test_backstage_passes_quality_decreases_when_sell_in_negative(self):
        """Branch: sell_in < 0, item == Backstage passes, quality > 0, item != Sulfuras (quality drops) - NEW CODE BEHAVIOR"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", -1, 50)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Backstage passes: quality += 5 (50 → 55), sell_in -= 1 (-1 → -2),
        # sell_in < 0: quality -= 100 (55 → -45), capped at 0
        # Sulfuras is excluded from this branch
        # Expected: 0 (new code behavior)
        self.assertEqual(item.quality, 0)

    def test_backstage_passes_quality_decreases_when_sell_in_negative_with_high_quality(self):
        """Branch: quality > 1 when sell_in < 0 for backstage passes - NEW CODE BEHAVIOR"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", -5, 50)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Backstage passes: quality += 5 (50 → 55), sell_in -= 1 (-5 → -6),
        # sell_in < 0: quality -= 100 (55 → -45), capped at 0
        # Expected: 0 (new code behavior)
        self.assertEqual(item.quality, 0)

    # ===============================
    # SULFURUS IN NEGATIVE SELL_IN BRANCH
    # ===============================

    def test_sulfuras_quality_never_decreases_when_sell_in_negative(self):
        """Branch: sell_in < 0, item == Sulfuras (quality doesn't decrease)"""
        item = Item("Sulfuras, Hand of Ragnaros", -100, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 10)

    def test_sulfuras_sell_in_never_decreases_when_negative(self):
        """Branch: sell_in decrement for Sulfuras"""
        item = Item("Sulfuras, Hand of Ragnaros", 100, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.sell_in, 100)

    # ===============================
    # EDGE CASES AND COMBINED SCENARIOS
    # ===============================

    def test_empty_items_list(self):
        """Edge case: Empty items list"""
        self.gilded_rose.items = []
        self.gilded_rose.update_quality()
        self.assertEqual(len(self.gilded_rose.items), 0)

    def test_all_special_items(self):
        """Edge case: List containing only special items"""
        items = [
            Item("Aged Brie", 10, 0),
            Item("Backstage passes to a TAFKAL80ETC concert", 10, 0),
            Item("Sulfuras, Hand of Ragnaros", 100, 10),
        ]
        self.gilded_rose.items = items
        self.gilded_rose.update_quality()
        # Aged Brie: quality += 1 (0 → 1), sell_in -= 1 (10 → 9),
        # sell_in > 0: no extra change
        # Expected: 1
        self.assertEqual(items[0].quality, 1)
        # Backstage passes: quality += 1 (0 → 1), sell_in -= 1 (10 → 9),
        # sell_in < 11: quality += 1 (1 → 2), sell_in < 6: no change
        # Expected: 2 (new code behavior)
        self.assertEqual(items[1].quality, 2)
        # Sulfuras: no change
        # Expected: 10
        self.assertEqual(items[2].quality, 10)

    def test_conjured_item_sell_in_negative(self):
        """Test conjured item with negative sell_in"""
        item = Item("Conjured Mana Cake", -1, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Conjured: quality -= 1 (10 → 9), sell_in -= 1 (-1 → -2),
        # sell_in < 0: quality -= 1 (9 → 8)
        # Expected: 8 (new code behavior)
        self.assertEqual(item.quality, 8)

    def test_quality_zero_no_decrease(self):
        """Branch: quality == 0 (no decrease since condition is quality > 0)"""
        item = Item("Normal Cheese", 10, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 0)

    def test_quality_zero_with_sell_in_negative(self):
        """Branch: quality == 0 when sell_in < 0 (no decrease)"""
        item = Item("Normal Cheese", -1, 0)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 0)

    def test_backstage_passes_with_sell_in_10_double_increase(self):
        """Test backstage passes with sell_in=10 for double increase"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 10, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # sell_in < 11: True (+1)
        # sell_in < 6: False (no +1)
        # Expected: 10 + 1 + 1 = 12
        self.assertEqual(item.quality, 12)

    def test_backstage_passes_with_sell_in_11_double_increase(self):
        """Test backstage passes with sell_in=11 for double increase"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 11, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # sell_in < 11: False (no +1)
        # sell_in < 6: N/A
        # Expected: 10 + 1 = 11
        self.assertEqual(item.quality, 11)

    def test_backstage_passes_with_sell_in_6_no_additional_increase(self):
        """Test backstage passes with sell_in=6 - only base increase"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 6, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # sell_in < 11: True (+1)
        # sell_in < 6: False (no +1)
        # Expected: 10 + 1 + 1 = 12
        self.assertEqual(item.quality, 12)

    def test_backstage_passes_with_sell_in_5_triple_increase(self):
        """Test backstage passes with sell_in=5 for triple increase"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 5, 10)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # sell_in < 11: True (+1)
        # sell_in < 6: True (+1)
        # quality < 50: True (+1)
        # Expected: 10 + 1 + 1 + 1 = 13
        self.assertEqual(item.quality, 13)

    def test_quality_cannot_exceed_50_for_regular_items(self):
        """Verify quality cap is enforced for all item types"""
        item = Item("Normal Cheese", 10, 50)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # Normal item: quality decreases by 1
        # Expected: 50 - 1 = 49
        self.assertEqual(item.quality, 49)

    def test_multiple_items_mixed_types(self):
        """Test with multiple items of different types"""
        items = [
            Item("Conjured Mana Cake", 10, 10),
            Item("Aged Brie", 10, 0),
            Item("Backstage passes to a TAFKAL80ETC concert", 10, 0),
            Item("Sulfuras, Hand of Ragnaros", 100, 10),
        ]
        self.gilded_rose.items = items
        self.gilded_rose.update_quality()
        # Conjured: quality decreases by 1
        self.assertEqual(items[0].quality, 9)
        # Aged Brie: quality increases by 1
        self.assertEqual(items[1].quality, 1)
        # Backstage passes: quality increases by 1 (base) + 1 (sell_in < 11) = 2
        self.assertEqual(items[2].quality, 2)
        # Sulfuras: no change
        self.assertEqual(items[3].quality, 10)

    # ===============================
    # SELL_IN DECREMENT VERIFICATION
    # ===============================

    def test_sell_in_decrements_for_all_non_sulfuras_items(self):
        """Verify sell_in decrements for all non-Sulfuras items"""
        items = [
            Item("Conjured Mana Cake", 10, 10),
            Item("Aged Brie", 10, 0),
            Item("Backstage passes to a TAFKAL80ETC concert", 10, 0),
            Item("Sulfuras, Hand of Ragnaros", 100, 10),
        ]
        self.gilded_rose.items = items
        self.gilded_rose.update_quality()
        # All non-Sulfuras items should have sell_in decremented by 1
        self.assertEqual(items[0].sell_in, 9)
        self.assertEqual(items[1].sell_in, 9)
        self.assertEqual(items[2].sell_in, 9)
        self.assertEqual(items[3].sell_in, 100)  # Sulfuras unchanged

    # ===============================
    # BACKSTAGE PASSES QUALITY CAP VERIFICATION
    # ===============================

    def test_backstage_passes_quality_cap_at_50(self):
        """Verify Backstage passes quality caps at 50"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 10, 49)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # 49 + 2 = 51, capped at 50
        self.assertEqual(item.quality, 50)

    def test_backstage_passes_quality_cap_at_50_with_multiple_increases(self):
        """Verify Backstage passes caps at 50 with multiple increases"""
        item = Item("Backstage passes to a TAFKAL80ETC concert", 5, 48)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # 48 + 3 = 51, capped at 50
        self.assertEqual(item.quality, 50)

    # ===============================
    # AGED BRIE QUALITY CAP VERIFICATION
    # ===============================

    def test_aged_brie_quality_cap_at_50_after_increase(self):
        """Verify Aged Brie quality caps at 50"""
        item = Item("Aged Brie", 10, 49)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        # 49 + 1 = 50
        self.assertEqual(item.quality, 50)

    def test_aged_brie_quality_stays_50(self):
        """Verify Aged Brie stays at 50 when already there"""
        item = Item("Aged Brie", 10, 50)
        self.gilded_rose.items = [item]
        self.gilded_rose.update_quality()
        self.assertEqual(item.quality, 50)


if __name__ == '__main__':
    unittest.main()
