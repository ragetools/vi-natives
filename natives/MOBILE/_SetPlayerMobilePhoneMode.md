---
ns: MOBILE
aliases: ["_SET_MOBILE_PHONE_MODE_FOR_PED"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PLAYER_MOBILE_PHONE_MODE

```c
// 0xFB2F78A04FC0C8EE
void _SET_PLAYER_MOBILE_PHONE_MODE(Ped p0, int mode);
```

## Parameters
* **p0**:
* **mode**:

## Research
```json
{
 "rva": "0x04C17990",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Player ped -> phone component (145245a70, the one _SET_MOBILE_PHONE_STATE_FOR_PED writes) +0x90 = mode clamped >= 0; scripts set 2 when _GET_PLAYER_MOBILE_PHONE_MODE(PLAYER_PED_ID) != 2 and reset 0: the setter of that getter",
 "estimate": "MOBILE::_SET_MOBILE_PHONE_MODE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> phone component (145245a70, the one 0xC0E4 and 0x5401 write) +0x90 = arg clamped to 0..2; callers toggle 1 and 2 and reset 0 on PLAYER_PED_ID; the bracket is not ordered here"
}
```
