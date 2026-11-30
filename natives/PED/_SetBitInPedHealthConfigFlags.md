---
ns: PED
aliases: ["_SET_CAN_PED_TAKE_DAMAGE_TYPE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_BIT_IN_PED_HEALTH_CONFIG_FLAGS

```c
// 0x97A08EC5E58CA267
void _SET_BIT_IN_PED_HEALTH_CONFIG_FLAGS(Ped p0, int bit, BOOL toggle);
```

## Parameters
* **p0**:
* **bit**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BDD2D0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Sets or clears bit (n&31) of dword n>>5 in the array at +0x1c4 of the ped health config (getter shared by 27 damage natives). One call (ped,7,1) before 0x84A3. Name states exactly what the code does. | adjudicated (B)"
}
```
