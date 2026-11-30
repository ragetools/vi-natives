---
ns: MISC
aliases: ["_TRY_GET_POI_COORDS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRY_GET_LOCATION_COORDS

```c
// 0xB1C514F4193141C0
BOOL _TRY_GET_LOCATION_COORDS(int locationId, Vector3* outCoords);
```

## Parameters
* **locationId**:
* **outCoords**:

## Return value

## Research
```json
{
 "rva": "0x03E92B40",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142B14CF0 looks the id up in the active location manager 0x1498F80B8 (+0x40 table) and writes a 16-byte vector; scripts iterate location id arrays and copy x/y/z. | third blind reading agrees: _TRY_GET_LOCATION_COORDS"
}
```
