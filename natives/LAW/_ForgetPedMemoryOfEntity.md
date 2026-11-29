---
ns: LAW
confidence: rage.tools estimate low
---
## _FORGET_PED_MEMORY_OF_ENTITY

```c
// 0x308436E3C5EA8917
void _FORGET_PED_MEMORY_OF_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E84870",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_FORGET_PED_MEMORY_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, ped): ECS component type 6 of the first (141169b70) then 141d45140 with the second; called for each entity 920E collects with the player, and after _EVENT_FLUSH_ALL_EVENT_TRACKERS before CLEAR_PED_TASKS when wanted level is 0"
}
```
