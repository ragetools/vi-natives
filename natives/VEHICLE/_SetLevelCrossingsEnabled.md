---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LEVEL_CROSSINGS_ENABLED

```c
// 0x40522ACF0F6C96B9
void _SET_LEVEL_CROSSINGS_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A90250",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LEVEL_CROSSINGS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> global byte DAT_14a4b9bf0, read only by 143d30dd0 which masks bit 19 of a flag word; introprologue sets 1 next to DELETE_ALL_TRAINS / SET_RANDOM_TRAINS(false) and 0 on cleanup; noun guessed"
}
```
