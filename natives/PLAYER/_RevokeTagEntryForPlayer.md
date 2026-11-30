---
ns: PLAYER
aliases: ["SUPPRESS_CHARACTER_SWITCH"]
confidence: rage.tools estimate low
---
## _REVOKE_TAG_ENTRY_FOR_PLAYER

```c
// 0xC29F49177ABF643A
void _REVOKE_TAG_ENTRY_FOR_PLAYER(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044613F0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_REVOKE_TAG_ENTRY_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "Removes the (hash,id) pair from a list at +0xa0/+0x9c of the object from 140a54d90, then updates a 0x290-byte hash-map entry keyed by id; story000 calls it (0xA4BFC17A, id) from a 1000 ms script timer; noun guessed"
}
```
