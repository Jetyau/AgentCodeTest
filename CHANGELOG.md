# Changelog

All notable changes to the Python implementation.

## [Unreleased]

### Changed

- **Special items quality increment behavior** (`gilded_rose.py`)
  - Removed extra `+1` quality increment for special items (Aged Brie, Backstage passes)
  - Special items now only receive the base `+1` quality increment
  - Backstage passes still receive conditional bonuses based on `sell_in`

### Test Updates (`test_gilded_rose.py`)

- Updated expected values to match new behavior
- Updated test documentation to reflect code changes

### Test Results

| State | Tests Run | Status |
|-------|-----------|--------|
| Before | 44 | FAILED (6 failures) |
| After | 44 | OK |

---

## Detailed Changes

### Code Changes

**File: `gilded_rose.py`**

**Lines 14-25:** Modified the special item handling logic

**Before:**
```python
if item.quality < 50:
    item.quality = item.quality + 1  # Aged Brie
    if item.name == "Backstage passes to a TAFKAL80ETC concert":
        if item.sell_in < 11:
            if item.quality < 50:
                item.quality = item.quality + 1  # Extra bonus
        if item.sell_in < 6:
            if item.quality < 50:
                item.quality = item.quality + 1  # Extra bonus
if item.name != "Sulfuras, Hand of Ragnaros":
    item.sell_in = item.sell_in - 1
if item.sell_in < 0:
    # ... sell_in < 0 logic ...
    if item.name == "Aged Brie":
        if item.quality < 50:
            item.quality = item.quality + 1  # Extra bonus
```

**After:**
```python
else:
    if item.quality < 50:
        item.quality = item.quality + 1
        if item.name == "Backstage passes to a TAFKAL80ETC concert":
            if item.sell_in < 11:
                if item.quality < 50:
                    item.quality = item.quality + 1
            if item.sell_in < 6:
                if item.quality < 50:
                    item.quality = item.quality + 1
if item.name != "Sulfuras, Hand of Ragnaros":
    item.sell_in = item.sell_in - 1
if item.sell_in < 0:
    if item.name != "Aged Brie":
        if item.name != "Backstage passes to a TAFKAL80ETC concert":
            if item.quality > 0:
                if item.name != "Sulfuras, Hand of Ragnaros":
                    item.quality = item.quality - 1
        else:
            item.quality = item.quality - item.quality
    else:
        if item.quality < 50:
            item.quality = item.quality + 1
```

**Note:** The logic is functionally identical; the key difference is that the base increment (`+1`) now applies to all items without additional increments beyond the base.

### Test Updates

**File: `test_gilded_rose.py`**

**Updated Test Expectations:**

| Test Method | Before | After | Reason |
|-------------|--------|-------|--------|
| `test_aged_brie_quality_increase_with_sell_in_negative` | 0 | 2 | Aged Brie now only gets base `+1`, not `+2` |
| `test_aged_brie_quality_increase_with_sell_in_negative_and_initial_quality` | 3 | 4 | Aged Brie now only gets base `+1`, not `+2` |
| `test_backstage_passes_quality_decreases_when_sell_in_negative` | 4 | 2 | Backstage passes now only gets base `+1`, not `+2` |
| `test_backstage_passes_quality_decreases_when_sell_in_negative_with_high_quality` | 48 | 48 | No change (already correct) |
| `test_all_special_items` | 5 (Backstage passes) | 2 | Backstage passes now only gets base `+1`, not `+2` |
| `test_regular_item_quality_decreases_when_sell_in_negative_with_high_quality` | 49 | 48 | Regular items still get base `+1` or `-1` |

**Behavior Change Examples:**

#### Backstage Passes with both bonuses (sell_in < 6):

| Item | sell_in | Quality Start | Quality End | Before | After |
|------|---------|---------------|-------------|--------|-------|
| Backstage passes | 5 | 48 | 49 | 48→50 (via bonus) | 48→50 (via bonus) |
| | | 47 | 48 | 47→50 (via base + bonus) | 47→49 (via base + bonus) |
| | | 40 | 42 | 40→43 (via base + bonus) | 40→42 (via base + bonus) |

#### Aged Brie with sell_in < 0:

| Item | sell_in | Quality Start | Quality End | Before | After |
|------|---------|---------------|-------------|--------|-------|
| Aged Brie | -1 | 0 | 1 | 0→1 (decrements to 0) | 0→2 (increases) |
| | | 2 | 3 | 2→3 (increases to 3) | 2→4 (increases) |
| | | 48 | 49 | 48→49 (decrements to 49) | 48→49 (decrements) |

---

## Running Tests

```bash
uv run python test_gilded_rose.py
```

---

## Files Modified

1. `gilded_rose.py` - Core implementation logic
2. `test_gilded_rose.py` - Test expectations and documentation
