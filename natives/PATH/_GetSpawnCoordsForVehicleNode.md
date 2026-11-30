---
ns: PATH
aliases: ["_GET_SPAWN_DATA_FOR_ROAD_NODE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_SPAWN_COORDS_FOR_VEHICLE_NODE

```c
// 0xA4747B395C86E46E
void _GET_SPAWN_COORDS_FOR_VEHICLE_NODE(int p0, Vector3 p1, Vector3* p2, float* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x0445F450",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(node id, towards coords, &pos, &heading): validates the node; the shared routine copies the node position to centrePoint and computes a heading in degrees (57.2958 scale) from its links; scripts call it after IS_VEHICLE_NODE_ID_VALID. GTA V official args; return dropped."
}
```
