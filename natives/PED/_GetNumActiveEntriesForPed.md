---
ns: PED
confidence: rage.tools estimate low
---
## _GET_NUM_ACTIVE_ENTRIES_FOR_PED

```c
// 0x480901571F47CE59
Hash _GET_NUM_ACTIVE_ENTRIES_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84B90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_NUM_ACTIVE_ENTRIES_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> 14253d830 collects global records whose +0x48 is the ped and counts those stamped (+0x110) with the previous frame; scripts test ==1 next to TIME_SINCE_PED_LAST_SHOT; noun open"
}
```
