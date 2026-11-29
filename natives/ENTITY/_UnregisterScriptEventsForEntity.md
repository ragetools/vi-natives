---
ns: ENTITY
confidence: rage.tools estimate low
---
## _UNREGISTER_SCRIPT_EVENTS_FOR_ENTITY

```c
// 0x6033F30EB6812EBD
BOOL _UNREGISTER_SCRIPT_EVENTS_FOR_ENTITY(Entity p0);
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
 "estimate": "ENTITY::_UNREGISTER_SCRIPT_EVENTS_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: renamed for order: must sort after 82DF (_UNREGISTER_ENTITY_EVENT_HANDLER) and BB70, so the first-pass ..._CALLBACKS cannot hold; code: entity -> component FUN_14111dc50 (the damage-tracker component whose +0x10 object holds the damage history count +0x370, cleared by native helper 143c36110) -> 1437fe7e0 empties the map at +0x94/+0x98; returns whether a script thread is current; s"
}
```
