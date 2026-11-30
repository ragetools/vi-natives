---
ns: PED
aliases: ["_GET_PED_ITEM_TYPE"]
confidence: rage.tools estimate low
---
## _GET_PED_KNOWN_LOOT_TABLE

```c
// 0xF70DA920004908BA
Any _GET_PED_KNOWN_LOOT_TABLE(Ped p0);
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
 "estimate": "PED::_GET_PED_KNOWN_LOOT_TABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns (loot table id from the model/override table shared with SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT, u32 of an archetype record); script skips players and checks it against an enum. Must sort before GET_PED_LASSO_HOGTIE_FLAG; noun a guess."
}
```
