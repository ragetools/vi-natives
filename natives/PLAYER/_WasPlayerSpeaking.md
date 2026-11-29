---
ns: PLAYER
confidence: rage.tools estimate low
---
## _WAS_PLAYER_SPEAKING

```c
// 0x0550D1281090D5CA
int _WAS_PLAYER_SPEAKING(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A971F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_WAS_PLAYER_SPEAKING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> handler stores 0 and ignores the argument (compiled-out stub); the only caller tests it == 0 with _IS_SWITCH_PARTNER_ACTIVE and IS_ANY_SPEECH_PLAYING before letting the partner talk; must sort between 0xBCAE and WAYPOINT_PLAYBACK_GET_IS_AIMING; name is a guess"
}
```
