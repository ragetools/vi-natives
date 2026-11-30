---
ns: VEHICLE
aliases: ["_SET_VEHICLE_CONTROL_INPUTS"]
confidence: rage.tools exe-ghidra-consensus
---
## _ADD_VEHICLE_CONTROL_INPUT_MODIFIER

```c
// 0x15A392F3BE10012F
void _ADD_VEHICLE_CONTROL_INPUT_MODIFIER(Entity p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x038082A0",
 "calls": 39,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "Vehicle -> control input component (shared with _SET_VEHICLE_CONTROL_INPUT_FLOAT); copies a 7-cell struct (id hash, duration, floats) into the 0x48-byte entry list at +0x78 unless the id exists. Scripts follow it with 0xD37D (start) and 0xA6B7 (stop). | blind second reading: _ADD_VEHICLE_CONTROL_INPUT_MODIFIER"
}
```
