---
ns: VEHICLE
aliases: ["SET_VEHICLE_ALLOW_HOMING_MISSLE_LOCKON_SYNCED", "_SET_VEHICLE_ALLOW_BREAK_IN"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VEHICLE_ALL_LIGHTS_ON

```c
// 0x330984446DA4D737
void _SET_VEHICLE_ALL_LIGHTS_ON(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A91C00",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, bool): lights/siren state component 0x1c, two descriptor writes (146700b84, 1466cea30) of the bool; callers turn the engine on and SET_VEHICLE_LIGHTS(2) then this(1), billionairefun clears it; exact lights guessed | blind second reading: _SET_VEHICLE_ALL_LIGHTS_ENABLED",
 "scripthook_vi_guess": "SET_VEHICLE_ALLOW_HOMING_MISSLE_LOCKON_SYNCED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
