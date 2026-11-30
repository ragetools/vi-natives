---
ns: STATS
aliases: ["_STAT_ITEM_CONSUMED_BY_PED"]
confidence: rage.tools estimate low
---
## _STAT_ITEM_CONSUMED

```c
// 0x75799611F6C92911
void _STAT_ITEM_CONSUMED(Object p0, Hash p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464110",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "STATS::_STAT_ITEM_CONSUMED",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves an object, its carriable item; unless the flag is set derives food 0xA34B1939 / drink 0x543652CE from item tags, then logs via 143332580; scripts pass props with Hash(food)/Hash(drink)."
}
```
