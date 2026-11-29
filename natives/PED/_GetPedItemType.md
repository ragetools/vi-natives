---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_ITEM_TYPE

```c
// 0xF70DA920004908BA
Any _GET_PED_ITEM_TYPE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD140",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_ITEM_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_142145610: ped archetype (+0xf8) and component 0x12 record looked up by FUN_14136c410, returns 8 bytes (u32 id, u32 value +4); the one script checks the result with Enum.IsDefined, so it is an enum; noun is a guess; sorts after GET_PED_IS_GRAPPLING"
}
```
