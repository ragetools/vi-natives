---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_POSITIONED_LIGHT_DEFINITION

```c
// 0x0321DB0FF7E8A7FE
void _SET_POSITIONED_LIGHT_DEFINITION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045086D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_POSITIONED_LIGHT_DEFINITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index, int def) -> FUN_14450fea0: record (DAT_14a02d000+0x28)[index*0x90] +0x44 = def, then FUN_14235f7a0 copies that definition (list DAT_14a02d000+0x10) into the record: flags, intensity +0x58, cone angles +0x60..+0x74, RGB colour +0x78; +0x80 = 1. A gamemodes menu creates the record with 0x11368BCD95E31E73 (0 args) and edits colour 0x35C71FAC24C9D519, intensity 0x96E1A749575028"
}
```
