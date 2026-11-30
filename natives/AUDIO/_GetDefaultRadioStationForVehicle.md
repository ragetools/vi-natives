---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_DEFAULT_RADIO_STATION_FOR_VEHICLE

```c
// 0xBAA8C2B9A8A70C35
int _GET_DEFAULT_RADIO_STATION_FOR_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3EC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_DEFAULT_RADIO_STATION_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the vehicle, builds its audio settings from the archetype (14037d980/14037e810) and 142464850 picks an entry of its station hash list; script stores it while setting up recording playback; sorts GetCurrentTrackTime..GetDriverSeatIndex"
}
```
