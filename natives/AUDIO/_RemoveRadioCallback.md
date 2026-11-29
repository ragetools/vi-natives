---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_RADIO_CALLBACK

```c
// 0xFDCAF8B7B65A82CA
void _REMOVE_RADIO_CALLBACK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF7FE0",
 "calls": 64,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "14199ccc0: DAT_14ab5cdf8 (station table of 82C1) +0xd70 callback list and each sub-list at +0xf28: removes entries whose +0x14 id == arg; the id comes from 0x091882DE52B6EA54(System.Delegate); sorts after REMOVE_ENTITY_FROM_AUDIO_MIX_GROUP"
}
```
