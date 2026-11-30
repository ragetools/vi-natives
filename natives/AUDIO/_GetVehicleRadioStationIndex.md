---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _GET_VEHICLE_RADIO_STATION_INDEX

```c
// 0x33D8038EC5429B60
int _GET_VEHICLE_RADIO_STATION_INDEX(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF50E0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> int: vehicle audio FUN_14506c3d0, radio on (FUN_1451235f0) -> station (FUN_1409c9040) -> index in the engine list (FUN_1417f1ff0); 255 when the radio is off and -1 without audio, the GET_PLAYER_RADIO_STATION_INDEX convention; sorts after GET_VEHICLE_PED_IS_USING"
}
```
