---
ns: MISC
confidence: rage.tools estimate low
---
## _CONDITION_GET_ALL_ACTIVE

```c
// 0x8358A8449AB90357
int _CONDITION_GET_ALL_ACTIVE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF700",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CONDITION_GET_ALL_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&array) -> count: thunk 141ca0260 copies every non-empty hash of the active-hash table DAT_149df7a28/30 (the table 0xDB93 adds to, 0x622C removes from, 0xD0D3 tests) into a script array; sits between 0x622C and 0xD0D3; CONDITION is the wave-3 reader's unconfirmed noun for that table"
}
```
