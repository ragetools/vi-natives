---
ns: PED
confidence: rage.tools estimate low
---
## _GET_CURRENTLY_CARRIED_ENTITY

```c
// 0x4B9A8E71926063E3
Entity _GET_CURRENTLY_CARRIED_ENTITY(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82A20",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PED::_GET_CURRENTLY_CARRIED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the ped, 140a319b0(ped,1,0) picks the held weapon object or the carried prop from a ped component, and returns its handle (zero when none). Scripts check DOES_ENTITY_EXIST and two prop models on the player's result."
}
```
