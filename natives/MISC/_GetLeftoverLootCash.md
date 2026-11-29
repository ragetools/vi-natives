---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LEFTOVER_LOOT_CASH

```c
// 0xFAEE8DE190FD4A1A
int _GET_LEFTOVER_LOOT_CASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E866B0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_LEFTOVER_LOOT_CASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: entity -> component 144fa4e80 +0x1f0 int (-1 none); atmmugging adds an amount and writes back with 0xBBBABB26 beside SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT; must sort before GET_LENGTH_OF_LITERAL_STRING, so GET_LOOT_ cannot be used"
}
```
