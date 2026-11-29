---
ns: AUDIO
aliases: ["_REMOVE_OVERRIDE_AUDIO_CATEGORY"]
confidence: rage.tools exe-behaviour+list
---
## REMOVE_PORTAL_SETTINGS_OVERRIDE

```c
// 0x3F23BABC5DC9BDD9
void REMOVE_PORTAL_SETTINGS_OVERRIDE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF7F40",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash) -> 144851ee0 looks the hash up in map DAT_149e57650/58 (0x210-byte entries) and removes it; SET_PORTAL_SETTINGS_OVERRIDE (0x7E522A2A9192BA71, core 141df5350) resolves both its hashes as audio game objects of type 0x96 and inserts into that same map; scripts remove exactly the keys they set (0x8F22D9DF, 0x391826CA, f_1B8, f_34); sorts REMOVE_MEMBER_FROM_AI_GROUP < it < REMOVE_RADIO_CALLBACK;"
}
```
