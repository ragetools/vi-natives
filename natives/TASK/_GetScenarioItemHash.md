---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_SCENARIO_ITEM_HASH

```c
// 0xAFE15833077E8610
int _GET_SCENARIO_ITEM_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445ED80",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_SCENARIO_ITEM_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (point) -> hash: 1420f3520 scans the point's extensions (+0x28, count +0x48) for type 11 ((v & 0x3f8000) == 0x58000) and returns +0x10 of its record in pool DAT_14ab7f6e8; scripts check it with _COLLECTABLE_GET_CATEGORY and use it instead of DA0E's model; noun guessed"
}
```
