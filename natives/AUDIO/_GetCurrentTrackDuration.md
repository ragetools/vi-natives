---
ns: AUDIO
confidence: rage.tools exe-ghidra-medium
---
## _GET_CURRENT_TRACK_DURATION

```c
// 0xBD161DCEA2827A85
float _GET_CURRENT_TRACK_DURATION(Hash radioStation);
```

## Parameters
* **radioStation**:

## Return value

## Research
```json
{
 "rva": "0x04BF3CC0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Station hash -> station -> current track (same path as _GET_CURRENT_TRACK_TIME) -> returns the track length as float; scripts read it beside _GET_CURRENT_TRACK_TIME and test it <= 0.",
 "estimate": "AUDIO::_GET_CURRENT_TRACK_DURATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (station hash) -> float: station -> current track (FUN_145103000) -> FUN_144fc4550 returns track +0x350 (max with +0x350 minus a sub-object's +0x18); the elapsed position is 9F04, so this reads as the length; GTA V GET_CURRENT_TRACK_PLAY_TIME also sorts here but is the elapsed time; bracket _GET_CHARACTER_STAT_VALUE < x < GET_CURRENT_TRACK_SOUND_NAME"
}
```
