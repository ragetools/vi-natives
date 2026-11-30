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
 "estimate_evidence": "(point)->hash: 1420f3520 scans the point's extensions for type 11 and returns +0x10 of its pool record; gamemodes uses it in place of DA0E's model when non-zero; noun guessed"
}
```
