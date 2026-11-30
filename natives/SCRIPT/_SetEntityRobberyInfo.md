---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENTITY_ROBBERY_INFO

```c
// 0xD987FDDB1BFED843
BOOL _SET_ENTITY_ROBBERY_INFO(Object p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0446A0F0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "14446b7d0: same class dispatch as 0x42781B0042461BAD (RobberySafeInfo 0x5678D12F, RobberyTillInfo 0x4DA0B18B...) but writes the script object back (142e04d50, 142e04d10, 142ddd8d0); scripts get with 42781, change f_20, set with this"
}
```
