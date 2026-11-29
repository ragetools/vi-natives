---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_RADIO_STATION_TRACK_LIST

```c
// 0xB48309D0B2155BB0
void _ADD_RADIO_STATION_TRACK_LIST(int p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BF0ED0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "AUDIO::_ADD_RADIO_STATION_TRACK_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (station hash,hash,bool,bool): FUN_144c10370 finds the station in the radio manager (FUN_1409c9040(DAT_14ab5cdf8,hash)), resolves the second hash as an audio object of type 0x11 in store FUN_144ddb100(2) and passes both bools to FUN_142460d90(station,obj,b,b); callers pass station 0x48548C26 / 0xC774FDE1; bracket 0x0918 < x < 0x363F; type 0x11 = track list is a guess"
}
```
