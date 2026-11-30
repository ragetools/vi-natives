---
ns: LAW
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_PED_LAW_RECORDS_FOR_FACTION

```c
// 0xA69A47FF7FACE4E7
void _CLEAR_PED_LAW_RECORDS_FOR_FACTION(Ped p0, Hash faction, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **faction**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C06570",
 "calls": 57,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "ped law component (140d01e10) -> faction slot (141ba2a00) -> destroys its list of 0x180-byte records and zeroes count; scripts call it with Hash(\"law\") beside CLEAR_PLAYER_WANTED_LEVEL and _ABSOLVE_PED_FROM_WITNESSES",
 "estimate": "LAW::_CLEAR_PED_LAW_RECORDS_FOR_FACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, faction, int, bool), only ped and faction read: ped law component 140d01e10 -> jurisdiction slot 141ba2a00(faction; 0 = default +0xcc00) -> 141abe600 destroys its list of 0x180-byte records (count +1). Called with \"law\" after CLEAR_PLAYER_WANTED_LEVEL; sorts after _CLEAR_PED_CRIMES_FOR_FACTION"
}
```
