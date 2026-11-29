---
ns: AUDIO
confidence: rage.tools estimate low
---
## SET_RADIO_STATION_MUSIC_ONLY

```c
// 0xFD2745E884486216
void SET_RADIO_STATION_MUSIC_ONLY(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF92E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::SET_RADIO_STATION_MUSIC_ONLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (station hash, bool) -> station (1409c9040 on DAT_14ab5cdf8) +0x652 byte (the freeze flag is +0x650); the GTA V (name, bool) signature and the bracket fit; MUSIC_ONLY against IS_VISIBLE is not settled by the code"
}
```
