---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _RESET_VEHICLE_CUSTOM_TEXTURE

```c
// 0x627BE048D91DF1C7
void _RESET_VEHICLE_CUSTOM_TEXTURE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D8A0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_RESET_VEHICLE_CUSTOM_TEXTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> component 144e681d0 -> 143d45840: takes the vehicle's 144ec8c40 component and drawable (14037d880), passes an empty string object to 1438a34b0 and refreshes +0x508; shared.cs calls it once (flag bit 1) after CLEAR_PLAYER_WANTED_LEVEL in a vehicle-delivery cleanup; what is reset is a guess"
}
```
