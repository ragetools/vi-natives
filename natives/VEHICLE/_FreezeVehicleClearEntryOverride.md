---
ns: VEHICLE
aliases: ["_FREEZE_VEHICLE_AUDIO_CLEAR_FLAGS"]
confidence: rage.tools estimate low
---
## _FREEZE_VEHICLE_CLEAR_ENTRY_OVERRIDE

```c
// 0xF71B58FBDB6F515E
void _FREEZE_VEHICLE_CLEAR_ENTRY_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF2C60",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_FREEZE_VEHICLE_CLEAR_ENTRY_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "Same +0xF38 vehicle record as 0x29BC: zeroes the word at +0 and frees the record when all fields are zero; watercraftdog calls it on the boat when the player is given a seat preference."
}
```
