---
ns: PAD
aliases: ["_SET_NAMED_STATE_VALUE"]
confidence: rage.tools estimate low
---
## _SET_INPUT_PRESET

```c
// 0x5E0E983A5EDC26DE
void _SET_INPUT_PRESET(Hash p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7750",
 "calls": 137,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PAD::_SET_INPUT_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash,hash): FUN_144be2660 looks the first hash up in the map at 0x14ab77b90 (an input-action registry) and for an entry of kind 1 calls vfunc +0x50 with the second hash; scripts pair it with STOP_CONTROL_SHAKE. Noun guessed."
}
```
