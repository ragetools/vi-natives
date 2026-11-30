---
ns: PATH
aliases: ["_GET_LAST_DRAWN_ROUTE_POSITION_IN_GPS_SLOT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_LAST_END_POINT_OF_ROUTE_IN_GPS_SLOT

```c
// 0x249A764B1F4692DB
void _GET_LAST_END_POINT_OF_ROUTE_IN_GPS_SLOT(int slot, float* distance, Vector3* out_coords, Vector3* out_direction, BOOL flag);
```

## Parameters
* **slot**:
* **distance**:
* **out_coords**:
* **out_direction**:
* **flag**:

## Research
```json
{
 "rva": "0x03C0B660",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Shares the GPS-route engine function with _GET_POINT_OF_ROUTE_IN_GPS_SLOT; call site passes slot 3 after _HAS_ROUTE_IN_GPS_SLOT(3) and a negative distance, receiving a position and direction on the route. | third blind reading agrees: _GET_LAST_END_OF_ROUTE_IN_GPS_SLOT"
}
```
