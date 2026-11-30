---
ns: LAW
aliases: ["SET_DISABLE_AMBIENT_MELEE_MOVE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_AMBIENT_LAW_IGNORE_PED

```c
// 0xE34DDDDEB5DCE9F9
void _SET_AMBIENT_LAW_IGNORE_PED(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E90100",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "sets bit 4 of the ped's law component flags and, when set, rebuilds the default-jurisdiction record (+0xcc00) of the component; pay-n-spray script sets it beside _SET_CUSTOM_LAW_DISPATCH_RESPONSE | blind second reading: _SET_AMBIENT_LAW_IGNORE_PED",
 "scripthook_vi_guess": "SET_DISABLE_AMBIENT_MELEE_MOVE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
