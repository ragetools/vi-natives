---
ns: LAW
aliases: ["_SET_PED_LAW_BEHAVIOUR", "_SET_MISSION_ENTITY_FLAGS"]
confidence: rage.tools estimate low
---
## _SET_MISSION_ENTITY_BEHAVIOUR

```c
// 0x0E8BD0B87E6522A1
void _SET_MISSION_ENTITY_BEHAVIOUR(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90CC0",
 "calls": 33,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_MISSION_ENTITY_BEHAVIOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "143e95f80 resolves the ped, stores the value in a ped component (145812650) and updates a pooled flag bit; scripts pass 1 for combat cops and 2 for cop-group peds (third-party name _SET_PED_LAW_BEHAVIOUR does not sort here)"
}
```
