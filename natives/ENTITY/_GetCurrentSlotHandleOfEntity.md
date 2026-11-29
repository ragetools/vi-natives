---
ns: ENTITY
aliases: ["_GET_OPTIMAL_CARRY_CONFIG"]
confidence: rage.tools estimate low
---
## _GET_CURRENT_SLOT_HANDLE_OF_ENTITY

```c
// 0x1B73B694CB0FF758
unsigned int _GET_CURRENT_SLOT_HANDLE_OF_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C09480",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_CURRENT_SLOT_HANDLE_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, slot<3) -> int: 143c31250: 140a34eb0(DAT_14ab7f988, entity, slot), then 14120a580 turns it into a script handle; one call with slot 0; manager unknown; placeholder sorting after 4382 and before GET_DEADEYE_ABILITY_DEPLETION_DELAY"
}
```
