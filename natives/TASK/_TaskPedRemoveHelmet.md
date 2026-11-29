---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_PED_REMOVE_HELMET

```c
// 0x03660B6150CC4169
BOOL _TASK_PED_REMOVE_HELMET(Entity p0, BOOL p1, BOOL p2, int p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04BFA170",
 "calls": 6,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(ped, bool, bool, int, bool) -> bool: 14385f5d0 checks the ped wears an item of category 'helmets' (0x119F1244), 14384fe90 removes 'headwear' (0xF9AD1A06) and restores 'base' (0x44E21C90), then sets component +0xe48 flags; scripts call it on the player; must sort TASK_OPEN_VEHICLE_DOOR < x < TASK_POLICE (0x4BFA1E0), which rules out TASK_TAKE_OFF_HELMET"
}
```
