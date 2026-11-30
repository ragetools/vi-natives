---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_LAW_IGNORE_PED

```c
// 0x3C5C1656AED113D2
void _SET_LAW_IGNORE_PED(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E90A40",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "143e960e0 sets/clears bit 26 of +0x10 of the ped law component (1420a0320); airportheistfinale and robberdeathambush set it on tagged perschar peds beside config flags; meaning unread | third blind reading agrees: _SET_LAW_IGNORE_PED"
}
```
