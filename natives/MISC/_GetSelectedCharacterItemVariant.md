---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SELECTED_CHARACTER_ITEM_VARIANT

```c
// 0x0ACC0AA2A49B0ABF
unsigned int _GET_SELECTED_CHARACTER_ITEM_VARIANT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E87B00",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_SELECTED_CHARACTER_ITEM_VARIANT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (characterHash from _GET_PLAYER_CHARACTER_HASH, categoryHash) -> u32: 1427c5020 binary-searches persistent-character table DAT_1478aba10 (0x948 records) then its sub-table +0x10/+0x18 (16-byte entries) by category, returns entry +0xc; pair of 0xD8FB (+0x8); scripts use it as an index (1<<v, displayed v+1); categories include 0x9925C067 \"hats\""
}
```
