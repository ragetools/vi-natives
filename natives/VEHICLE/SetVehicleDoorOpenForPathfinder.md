---
ns: VEHICLE
aliases: ["_SET_VEHICLE_DOOR_LOCKED_IN_PLACE"]
confidence: rage.tools exe-behaviour+list
---
## SET_VEHICLE_DOOR_OPEN_FOR_PATHFINDER

```c
// 0x039B66B0C22181AA
void SET_VEHICLE_DOOR_OPEN_FOR_PATHFINDER(Vehicle p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A92DC0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "144a9dc10 (vehicle, door, bool): door == -1 loops every door entry (stride 0xc0) else finds one by index, sets/clears state 4 in bits 0..2 of +0x5c, then on comp 144ed8740: if +0x5c bit 1 calls 145461e90 (queues the entity into a pending-add list, the GTA V command's MaybeAddDynamicObject) and if +0x54 > 0 calls 140a9ae40 (updates the entity's record in a 0x6a0-stride table of at most 0x800 dynami"
}
```
