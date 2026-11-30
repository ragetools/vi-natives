---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_RADIO_STATION_TRACK_LIST

```c
// 0xB48309D0B2155BB0
void _ADD_RADIO_STATION_TRACK_LIST(Hash station, Hash trackList, BOOL p2, BOOL p3);
```

## Parameters
* **station**:
* **trackList**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BF0ED0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "FUN_144c10370 finds the station by hash in the radio manager (FUN_1409c9040), resolves the second hash as an audio object of type 0x11 and adds it to the station; scripts pass (0x48548C26, list, 1, 1) | third blind reading agrees: _ADD_RADIO_STATION_TRACK_LIST"
}
```
