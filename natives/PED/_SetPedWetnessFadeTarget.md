---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_WETNESS_FADE_TARGET

```c
// 0xFD9C071918446FC4
void _SET_PED_WETNESS_FADE_TARGET(Ped p0, float value);
```

## Parameters
* **p0**:
* **value**:

## Research
```json
{
 "rva": "0x04BDABB0",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Wetness component +0x3a4 = float, one of the fields _SET_PED_WETNESS_AMOUNT writes. Scripts set 1.0 beside SET_PED_WETNESS_HEIGHT(1.0)/_SET_PED_WETNESS_AMOUNT(1.0), and 0 when clearing. | blind second reading: _SET_PED_WETNESS_FADE_SPEED"
}
```
