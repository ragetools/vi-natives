---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SELECTED_CHARACTER_ITEM

```c
// 0xD8FB6FBC27A4DA76
int _GET_SELECTED_CHARACTER_ITEM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E87B60",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_SELECTED_CHARACTER_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (characterHash, categoryHash) -> hash: 1427c4e70 same persistent-character sub-table lookup as 0x0ACC, returns entry +0x8 (an item hash compared with script item hashes); X_VARIANT sorts before X, matching handler order 0x0ACC < 0xD8FB"
}
```
