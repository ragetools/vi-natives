---
ns: PLAYER
aliases: ["_IS_WANTED_LEVEL_SUPPRESSED"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_WANTED_LEVEL_DISABLED

```c
// 0x607BEC74A4846816
BOOL _IS_WANTED_LEVEL_DISABLED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8C7E0",
 "calls": 51,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "law component: 1400ea540 (+0x14 bit 5 or +0x5f38) or +0xcc64 bit 2; scripts call _SET_DISABLE_PLAYER_WANTED_LEVEL(PLAYER_PED_ID, 1) only when it returns 0",
 "estimate": "PLAYER::_IS_WANTED_LEVEL_SUPPRESSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: law component 14053c150: 1400ea540 (flags +0x14 bit 5, +0x5f38, +0x5f40) or byte +0xcc64 bit 2; used 30+ times on PLAYER_PED_ID as a gate; the meaning of the bits is a guess"
}
```
