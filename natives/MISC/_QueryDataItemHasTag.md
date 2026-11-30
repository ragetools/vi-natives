---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _QUERY_DATA_ITEM_HAS_TAG

```c
// 0xD4CB61185D342A33
BOOL _QUERY_DATA_ITEM_HAS_TAG(int tag, int item);
```

## Parameters
* **tag**:
* **item**:

## Return value

## Research
```json
{
 "rva": "0x045046D0",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Finds the record by key and searches its u32 list (+0x4c count, +0x50 array) for the tag; scripts test GET_PED_QUALITY results for tags such as Legendary.",
 "estimate": "MISC::_QUERY_DATA_ITEM_HAS_TAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag hash, key) -> bool: FUN_1401a3430(key) finds a record in hash map DAT_149e2ff18 (0x1310-byte groups), FUN_1402f4220 searches its u32 list (+0x4C count, +0x50 array) for the tag; scripts pass GET_PED_QUALITY of a dead animal with 0x9AF9189B, and other item keys; nouns guessed; must sort before 0x1011"
}
```
