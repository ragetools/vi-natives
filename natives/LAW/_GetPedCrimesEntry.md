---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_CRIMES_ENTRY

```c
// 0xB508B6766FBBCC27
BOOL _GET_PED_CRIMES_ENTRY(Entity p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C1AEC0",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, record id, &struct) -> bool: 142081f90 fills the same struct 0x034A consumes (f_C ped, f_1C crime type hash, f_20 hash list, f_28 coords, f_3C minutes, f_50 flag); scripts read ids from 0x6FA1/0x5637/0x1B17 then switch on f_1C (0xDCE6E966, 0xB846A9F9 ... the types 0x034A records)"
}
```
