---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_SCRIPT_AREA

```c
// 0x3B648C6FCA9BB8DD
unsigned int _CREATE_SCRIPT_AREA(int p0, Any* p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C18BB0",
 "calls": 585,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(uint name/id, script shape object, unused) -> 143c20cf0: converts the script shape (143c1c5d0(obj,1)), allocates a 0xe0 area, +0x18 = shape, +0x10 = +0x14 = arg1, registers it (1417aaa90), returns the id at +0x14; scripts store it and pass it to _APPLY_PRESET_TO_SCRIPT_AREA and _ATTACH_SCRIPT_AREA_TO_ENTITY"
}
```
