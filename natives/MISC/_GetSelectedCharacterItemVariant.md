---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SELECTED_CHARACTER_ITEM_VARIANT

```c
// 0x0ACC0AA2A49B0ABF
Hash _GET_SELECTED_CHARACTER_ITEM_VARIANT(int p0, int p1);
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
 "estimate_evidence": "Binary-searches the persistent-character table (0x948-byte records) by character hash, then its sub-table by category hash, returns entry +0xC; scripts pass _GET_PLAYER_CHARACTER_HASH and use the value as a bit index next to 0xD8FB (item)."
}
```
