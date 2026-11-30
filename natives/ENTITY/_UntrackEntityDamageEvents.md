---
ns: ENTITY
aliases: ["_UNREGISTER_SCRIPT_EVENTS_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _UNTRACK_ENTITY_DAMAGE_EVENTS

```c
// 0x6033F30EB6812EBD
BOOL _UNTRACK_ENTITY_DAMAGE_EVENTS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C17D80",
 "calls": 144,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_UNTRACK_ENTITY_DAMAGE_EVENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "143c21c10: when the script handler exists, entity's damage-tracker component (shared with CLEAR_ENTITY_LAST_DAMAGE_ENTITY, RESURRECT_PED) releases its registration list +0x94/+0x98; returns whether a handler exists; scripts call it on vehicles at cleanup"
}
```
