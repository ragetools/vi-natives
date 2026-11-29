---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _JUNCTION_GET_ENTRANCE_INFO

```c
// 0xC20997AF2658F6AD
BOOL _JUNCTION_GET_ENTRANCE_INFO(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04469A90",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(junction id, entrance index, out 0x40 struct) -> bool; 144f4a800 = junction by 16-bit id; entrance stride 0x50: position +0x28, heading atan2(-x,y) of +0x34/+0x38, +0x44 ushort, flags +0x4b bits, light state 1451eb740 (0/1/2 -> 3 with flags) to out+0x30 and a timer 1451eb9e0 to out+0x34; script: junction id from 0x59B3347D71B7FBF2 (junction at coords, 144484970 -> +0xbe0) and entrance from 0x9504"
}
```
