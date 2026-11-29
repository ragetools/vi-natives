---
ns: AUDIO
confidence: rage.tools estimate low
---
## _CLEAR_RADIO_STATION_OVERRIDE

```c
// 0x6EDC1C472F721353
void _CLEAR_RADIO_STATION_OVERRIDE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF2B70",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_CLEAR_RADIO_STATION_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (station hash): FUN_1409c9040 maps the hash to a radio station (0xEBE23568 picks a random one); FUN_142461840 zeroes +0x5EC/+0x5F4/+0x5E8, frees +0x5F8 and refreshes the track list (FUN_14245f1d0); called with station 0x48548C26 also passed to the track getters; bracket ends at FREEZE_MICROPHONE"
}
```
