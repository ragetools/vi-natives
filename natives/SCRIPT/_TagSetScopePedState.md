---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_SET_SCOPE_PED_STATE

```c
// 0x06FB542BB1BCCDC7
void _TAG_SET_SCOPE_PED_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468510",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(scope, value) -> 14446f330 walks the current script's scope (142a1dcb0) and for ped/perschar items sets decorator 0x4C481189 to value (lambda 14446f670), the per-scope form of shipped _TAG_SET_LIST_PED_STATE; scripts call (scope, 0) before _TAG_DEACTIVATE_SCOPE; conflicts with x13's low _TAG_SET_MODEL_HIDE order for 0x0570"
}
```
