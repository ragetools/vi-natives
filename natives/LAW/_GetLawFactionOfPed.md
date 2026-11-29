---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_LAW_FACTION_OF_PED

```c
// 0x9AB9EA8A6F0865EC
int _GET_LAW_FACTION_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C1AC50",
 "calls": 50,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_GET_LAW_FACTION_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped 14526e340 -> 145daa490: law component (144f68b80 via +0x9c) default jurisdiction slot +0xcc00 -> 140019da0 -> faction id, 0 for a null ped; scripts feed it straight into _CLEAR_PED_CRIMES_FOR_FACTION(ped, this(ped or null), ped); the A..S names before it give no usable bracket here"
}
```
