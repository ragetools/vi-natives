---
ns: VOLUME
confidence: rage.tools estimate low
---
## _CLEAR_VOLUME_SCRIPT_OWNERSHIP

```c
// 0x45E4187C92A06196
void _CLEAR_VOLUME_SCRIPT_OWNERSHIP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7FE00",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VOLUME::_CLEAR_VOLUME_SCRIPT_OWNERSHIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume) -> 140e49db0 (class 0x2a72c62b) -> 14266dbd0: checks the script handler owning it (144e3bfa0/144e8f430), removes it there (14266d5e0) then 14266dc90; called on a ped's defensive volume just before REMOVE_PED_DEFENSIVE_AREA; DELETE_VOLUME is a different handler"
}
```
