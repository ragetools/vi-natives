---
ns: MAP
aliases: ["SET_GRAVITY_LEVEL"]
confidence: rage.tools estimate low
---
## _SET_ID_OF_ACTIVE_POI_SET

```c
// 0x469B4D7149A5CD26
void _SET_ID_OF_ACTIVE_POI_SET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E907E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_ID_OF_ACTIVE_POI_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> void: 143e962f0 stores it in 0x1498f8044, inside the POI manager block 0x1498f8030..0x1498f8148 (0x3F78 / 0xB405 / 0x05A3 / 0x1911); nothing in the executable reads that global; gamemodes passes a record field; noun guessed from the block",
 "scripthook_vi_guess": "SET_GRAVITY_LEVEL",
 "scripthook_vi_confidence": "inferred-medium"
}
```
