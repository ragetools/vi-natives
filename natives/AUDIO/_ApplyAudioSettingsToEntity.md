---
ns: AUDIO
confidence: rage.tools estimate low
---
## _APPLY_AUDIO_SETTINGS_TO_ENTITY

```c
// 0xFCBF9A1833FF0D29
BOOL _APPLY_AUDIO_SETTINGS_TO_ENTITY(Entity p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF1140",
 "calls": 11,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "AUDIO::_APPLY_AUDIO_SETTINGS_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, bool) -> bool: FUN_144c0fed0 finds an audio object of type 0x121 in store FUN_144ddb100(0) (FUN_144e7e0f0) and applies it to the entity (FUN_145eb1a10/145abfcc0, or FUN_14246ff90 on the other path), the pattern of 0xBB47 with type 0x36; literal 0xD97DFED4 on tagged objects; bracket after 0x8E9A, before _AUDIO_ASSET_CREATE"
}
```
