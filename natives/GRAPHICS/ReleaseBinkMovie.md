---
ns: GRAPHICS
aliases: ["_RELEASE_SCRIPTED_MAP_ANIMATION"]
confidence: rage.tools exe-ghidra-official
---
## RELEASE_BINK_MOVIE

```c
// 0x1F33DC2C833FD48B
void RELEASE_BINK_MOVIE(int binkMovie);
```

## Parameters
* **binkMovie**:

## Research
```json
{
 "rva": "0x03C10830",
 "calls": 40,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Releases resource type 0x21 by id through the streaming manager vfunc +0xa8; every call site runs SET_BINK_MOVIE_VOLUME/STOP_BINK_MOVIE on the same id first and then sets the id to -1.",
 "estimate": "OBJECT::_RELEASE_SCRIPTED_MAP_ANIMATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> map-entity manager 140a54d90 vfunc +0xa8(mgr, 0x21, id, 0, 1); same ids as A501 (created by 0x41A3, played by A501); shared 34 of 40 calls; sorts after _RELEASE_POSTFX"
}
```
