---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _DOES_OBJECT_EXIST

```c
// 0xE72C15645374D90C
BOOL _DOES_OBJECT_EXIST(Object p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A80CF0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(object) -> bool: true when the handle resolves through 14133bbd0, the class 0x9CEC50B6 = CObject check; scripts call it on a held object before reading its position with 0x1D4245553D40C914; sorts between 0x038E and 0xE92B (DOES_VEHICLE_HAVE_A..)"
}
```
