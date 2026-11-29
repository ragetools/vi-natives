---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_PLAYER_RADIO_STATION_HAS_CHANGED

```c
// 0x53342055DCF38688
BOOL _GET_PLAYER_RADIO_STATION_HAS_CHANGED(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4860",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_PLAYER_RADIO_STATION_HAS_CHANGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> bool: player vehicle audio (FUN_144fd4560) byte +0x3D7 bit 0 ANDed with the argument, or vfunc +0x68 when the argument is false and the bit is set; only HAS_* fits between ..._GENRE and ..._HASH; meaning unread"
}
```
