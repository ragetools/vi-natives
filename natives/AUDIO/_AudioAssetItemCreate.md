---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_ASSET_ITEM_CREATE

```c
// 0x67CFF02EF5DC43A0
int _AUDIO_ASSET_ITEM_CREATE(int p0, int p1, BOOL p2, BOOL p3);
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
 "rva": "0x04BF1540",
 "calls": 818,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(assetSlot, hash, bool, bool) -> item slot: 144c0fa40 -> 144864d90 finds or creates a slot in the 32 x 0x60 pool at 14aa53888 (reused when hash and parent match), parent asset at +0x18; vtable init 141c8b2f0 looks the hash up in the parent's store and builds a handler typed by the entry's type; scripts call it on 9A1E's result and pass the item to EC81"
}
```
