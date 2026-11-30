---
ns: TASK
aliases: ["TASK_GOTO_ENTITY_OFFSET_XYZ_AIMING"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_GOTO_ENTITY_OFFSET_XYZ_AIMING

```c
// 0x7BBFF09D6FE42966
void _TASK_GOTO_ENTITY_OFFSET_XYZ_AIMING(Entity p0, Entity target, BOOL p2, int duration, float radius, float xOffset, float yOffset, float zOffset, int flags);
```

## Parameters
* **p0**:
* **target**:
* **p2**:
* **duration**:
* **radius**:
* **xOffset**:
* **yOffset**:
* **zOffset**:
* **flags**:

## Research
```json
{
 "rva": "0x044C6500",
 "calls": 1,
 "arg_cells": 11,
 "return_cells": 0,
 "evidence": "handler reaches go-to-entity (TASK_GO_TO_ENTITY, TASK_GOTO_ENTITY_OFFSET_XY) and weapon/drive-by callees; one call (ped, target, 0, 1000, 3.5, -2.0, -2.0, x, 0); sorts before TASK_GOTO_ENTITY_OFFSET_XY | third blind reading agrees: TASK_GOTO_ENTITY_AIMING"
}
```
