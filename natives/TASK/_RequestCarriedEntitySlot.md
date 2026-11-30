---
ns: TASK
aliases: ["_REQUEST_PED_CARRY_ENTITY"]
confidence: rage.tools estimate low
---
## _REQUEST_CARRIED_ENTITY_SLOT

```c
// 0x7732FA1794976637
void _REQUEST_CARRIED_ENTITY_SLOT(Entity p0, Entity p1, Hash p2, int p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044C2340",
 "calls": 60,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "TASK::_REQUEST_CARRIED_ENTITY_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped (type 3) + entity flagged 0x100 at +0xec: finds the ped's carry task (0x12a) entry for the entity and calls 1417b7110 with the slot; scripts pass human_right_hand/0 and then block the left-hand slot or set the carrying flag"
}
```
