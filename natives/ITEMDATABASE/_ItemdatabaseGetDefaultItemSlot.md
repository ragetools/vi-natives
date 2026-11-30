---
ns: ITEMDATABASE
aliases: ["_GET_DEFAULT_ITEM_SLOT_INFO", "_ITEMDATABASE_GET_FIRST_FIT_SLOT"]
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_GET_DEFAULT_ITEM_SLOT

```c
// 0xA827E8BD9BAD4E2C
Hash _ITEMDATABASE_GET_DEFAULT_ITEM_SLOT(Hash item, Hash container, int p2);
```

## Parameters
* **item**:
* **container**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D4C0",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Returns the first slot in item A's fits-slot list (+0x28/+0x30) that item B's has-slot list (+0x18/+0x20) offers, else 0xA1212100; scripts compare with 0xA1212100. Dump name INVENTORY::_GET_DEFAULT_ITEM_SLOT_INFO.",
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_FIRST_FIT_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item, containerItem, p2 unused) -> hash: 141a4aa00 on DAT_14abb6920 takes the slot list of item A (+0x28, count +0x30) and returns the first slot item B lists (+0x18, count +0x20, 14333a330), else 0xA1212100; precedes _ITEMDATABASE_GET_FITS_SLOT_COUNT (listing-guess)"
}
```
