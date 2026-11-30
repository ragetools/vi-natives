---
ns: VEHICLE
aliases: ["_GET_HAS_VEHICLE_STATE_TYPE"]
confidence: rage.tools estimate low
---
## _GET_HEADLIGHT_STATE_OF_VEHICLE

```c
// 0x869C1F4818C690F1
Hash _GET_HEADLIGHT_STATE_OF_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83380",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_HEADLIGHT_STATE_OF_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle state component (shared with IS_VEHICLE_SIREN_ON) byte +0x60 & 7, 1 when no vehicle. keysmodshoptutorial proceeds when the player's vehicle reports 0 or 2. Meaning of the state guessed."
}
```
