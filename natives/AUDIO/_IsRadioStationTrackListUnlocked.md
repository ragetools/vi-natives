---
ns: AUDIO
aliases: ["_IS_RADIO_STATION_TRACK_LIST_ACTIVE"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_RADIO_STATION_TRACK_LIST_UNLOCKED

```c
// 0xF1FD815062F68265
BOOL _IS_RADIO_STATION_TRACK_LIST_UNLOCKED(Hash radioStation, Hash trackList);
```

## Parameters
* **radioStation**:
* **trackList**:

## Return value

## Research
```json
{
 "rva": "0x04BF66F0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "144c06480: station via radio table, track list hash resolved as game object type 0x11, checked against the station's lists (+0x360/+0x3b8); shares callees with LOCK/UNLOCK_RADIO_STATION_TRACK_LIST; scripts skip setup when true",
 "estimate": "AUDIO::_IS_RADIO_STATION_TRACK_LIST_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (station hash, hash) -> bool: station via FUN_1409c9040, FUN_142461d10 resolves the hash as game object type 0x11 (store 2) and checks it against the station's current list +0x360 and state bits; type 0x11 next to the type 0x12 track of 998A; bracket IS_RADIO_RETUNING < x < 0x4924"
}
```
