---
ns: PED
confidence: rage.tools estimate low
---
## _SET_ALLOW_AMBIENT_REACTIONS

```c
// 0x67530AF895703165
void _SET_ALLOW_AMBIENT_REACTIONS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD5900",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ALLOW_AMBIENT_REACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> decision maker FUN_144fdf400 -> FUN_14100fb40 sets bit1 of +0xd60; engine reset FUN_14100fb10 sets it together with the non-temporary-event block bit (+0x10 bit4); scripts toggle it 0/1 alongside suppress/unsuppress of event types (0xEB91/0x14D7); bracket narrows to (SET_ACCURACY_AGAINST_LOCAL_PLAYER_MODIFIER, SET_ALLOW_LOCKON_TO_PED_IF_FRIENDLY=0xEA1A); wording is a guess"
}
```
