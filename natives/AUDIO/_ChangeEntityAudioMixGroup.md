---
ns: AUDIO
confidence: rage.tools estimate low
---
## _CHANGE_ENTITY_AUDIO_MIX_GROUP

```c
// 0xBB4785FF35F169D8
BOOL _CHANGE_ENTITY_AUDIO_MIX_GROUP(Entity p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BF27C0",
 "calls": 28,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "AUDIO::_CHANGE_ENTITY_AUDIO_MIX_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, bool, bool) -> bool: FUN_144c0e3f0 finds an audio object of type 0x36 in store FUN_144ddb100(2) and attaches it to the entity (FUN_142432680/142432760/14173bd90, or FUN_1407af4e0(DAT_14ab5cdf8)/14246fb50), the twin of 0xFCBF; called on vehicles and peds with hashes such as 0x808A7972; mix group is the earlier model guess; bracket CANCEL_MUSIC_EVENT < x < CLEAR_CONVER"
}
```
