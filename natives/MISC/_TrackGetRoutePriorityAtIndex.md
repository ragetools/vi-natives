---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _TRACK_GET_ROUTE_PRIORITY_AT_INDEX

```c
// 0x8C3B1C2AAB1A95DF
BOOL _TRACK_GET_ROUTE_PRIORITY_AT_INDEX(int track, int index, Any* outValue);
```

## Parameters
* **track**:
* **index**:
* **outValue**:

## Return value

## Research
```json
{
 "rva": "0x04A96210",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Same track map; route by index (as _TRACK_GET_ROUTE_AT_INDEX), writes int +0x34; the script keeps the route with the largest value. | blind second reading: _TRACK_GET_ROUTE_PRIORITY_AT_INDEX"
}
```
