---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_ASSET_CREATE

```c
// 0x9A1EC039FD93F37D
int _AUDIO_ASSET_CREATE(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF1300",
 "calls": 680,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(kind, hash, bool) -> slot: 144c0fae0 finds or creates a slot in the 16 x 0x80 pool at 14aa53008 keyed by hash, stores kind at +0x28 (0/2/6 = audio metadata store index; vtable init 141b834d0 resolves the hash in that store, type 0x21 for store 6) and the bool at +0x78; scripts pass the slot to 67CF; class noun chosen to sort before the item and sound set classes"
}
```
