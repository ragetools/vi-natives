---
ns: HUD
aliases: ["_SET_SCRIPT_LAW_MUSIC_STATE"]
confidence: rage.tools estimate low
---
## _SET_SCRIPT_UI_STATE_HASH

```c
// 0xA620727E5E485B16
void _SET_SCRIPT_UI_STATE_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9380",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_SCRIPT_UI_STATE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) stored at DAT_14ab73228+0x311c; shared.cs calls it right after BCE5 (+0x3128) in the wanted/incident state machine with a state hash; subsystem and meaning guessed"
}
```
