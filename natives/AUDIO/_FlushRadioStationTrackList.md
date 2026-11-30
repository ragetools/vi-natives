---
ns: AUDIO
aliases: ["_CLEAR_RADIO_STATION_OVERRIDE"]
confidence: rage.tools estimate low
---
## _FLUSH_RADIO_STATION_TRACK_LIST

```c
// 0x6EDC1C472F721353
void _FLUSH_RADIO_STATION_TRACK_LIST(int p0);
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
 "estimate": "AUDIO::_FLUSH_RADIO_STATION_TRACK_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "Maps a station hash to the radio station, zeroes +0x5E8..+0x5F4, frees the list at +0x5F8 and refreshes the track list; behaves like CLEAR_CUSTOM_RADIO_TRACK_LIST but that name breaks the order with its neighbours."
}
```
