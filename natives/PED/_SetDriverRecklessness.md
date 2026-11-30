---
ns: PED
aliases: ["_SET_MAX_SPEED_FACTOR_FOR_DRIVER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_DRIVER_RECKLESSNESS

```c
// 0x5C14911DCD0BCDF9
void _SET_DRIVER_RECKLESSNESS(Ped p0, float value);
```

## Parameters
* **p0**:
* **value**:

## Research
```json
{
 "rva": "0x04506D30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the ped, writes float clamped 0..1 at +0x184 of its driver data; script sets 0.9 beside SET_DRIVER_ABILITY/AGGRESSIVENESS for a boat chase driver. | third blind reading agrees: _SET_DRIVER_RECKLESSNESS"
}
```
