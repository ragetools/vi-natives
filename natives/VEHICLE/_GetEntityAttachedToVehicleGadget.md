---
ns: VEHICLE
aliases: ["_GET_ENTITY_ATTACHED_TO_VEHICLE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_ENTITY_ATTACHED_TO_VEHICLE_GADGET

```c
// 0x482590AB1FA75036
Entity _GET_ENTITY_ATTACHED_TO_VEHICLE_GADGET(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83020",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "Vehicle gadget component (shared with forklift, handler frame, digger arm natives): walks its list +0x28 (count +0x24), keeps the last gadget whose type vfunc returns 3 and returns the entity handle at +0x64. Scripts compare it with default and with a tagged entity.",
 "estimate": "VEHICLE::_GET_ENTITY_ATTACHED_TO_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> entity: component 14518cf60 list +0x28 (count +0x24), keeps the last entry whose vfunc +0x40 returns 3 and resolves its handle +0x64 (pool table DAT_14abbe7c0) to an entity handle (1402a6520); after GET_ENTITY_ATTACHED_TO_TOW_TRUCK"
}
```
